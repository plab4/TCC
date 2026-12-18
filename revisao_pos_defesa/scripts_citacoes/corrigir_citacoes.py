"""Corrige as chamadas de citação do TCC conforme a NBR 10520:2023, sobre a versão enviada à biblioteca.

Uso: python3 -I corrigir_citacoes.py <document.xml de entrada> <document.xml de saída> <registro.json>

A entrada é o document.xml do DOCX do autor, que gerou o PDF enviado, ou o da versão
superenxuta. O script faz duas coisas, nesta ordem:
1. confere as alterações que o autor fez no Word antes de enviar o PDF à biblioteca
   (composição da banca na folha de aprovação e parágrafo dos agradecimentos); se a
   entrada for a versão superenxuta, reproduz essas alterações com o texto do PDF enviado;
2. corrige as chamadas de citação, só antes do título "Referências":
   - "et al." em itálico;
   - sobrenomes com prefixo começando com maiúscula, como na entrada da lista de
     referências (DE LEVA, DE LOOZE, VAN DER MOLEN, VAN ENGELHOVEN);
   - entidade "suitX" com inicial maiúscula na chamada (entrada SUITX);
   - fonte da figura do circuito do exoesqueleto 2 com a página dentro dos parênteses.
Cada substituição tem a contagem esperada conferida; se a contagem não bater, nada é gravado.
"""
import copy
import json
import re
import sys

from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def texto(p):
    return "".join(t.text or "" for t in p.iter(W + "t"))


def trocar_em_wt(p, antigo, novo):
    """Troca 'antigo' por 'novo' dentro de cada w:t do parágrafo; devolve o número de trocas.

    Exige que cada ocorrência esteja inteira num único w:t (confere antes de trocar)."""
    n_par = texto(p).count(antigo)
    n = 0
    for t in p.iter(W + "t"):
        if t.text and antigo in t.text:
            n += t.text.count(antigo)
            t.text = t.text.replace(antigo, novo)
            if t.text != t.text.strip():
                t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    if n != n_par:
        raise SystemExit(f"ocorrência de {antigo!r} partida entre w:t em: {texto(p)[:80]!r}")
    return n


def _com_italico(rpr):
    """Devolve uma cópia de rPr (ou um rPr novo) com w:i e w:iCs na posição do esquema."""
    nrpr = copy.deepcopy(rpr) if rpr is not None else etree.Element(W + "rPr")
    idx = 0
    for i, c in enumerate(nrpr):
        if etree.QName(c).localname in ("rStyle", "rFonts", "b", "bCs"):
            idx = i + 1
    nrpr.insert(idx, etree.Element(W + "i"))
    nrpr.insert(idx + 1, etree.Element(W + "iCs"))
    return nrpr


def italico_et_al(p):
    """Separa cada 'et al.' num run próprio, com w:i e w:iCs; devolve o número de ocorrências.

    O run original é dividido em grupos consecutivos (redondo, itálico), na ordem dos filhos.
    Marcas sem largura, como w:lastRenderedPageBreak, que o Word grava ao salvar, ficam no
    grupo em que estavam; as demais propriedades e atributos do run são copiados para cada grupo."""
    n = 0
    for r in list(p.iter(W + "r")):
        if not any(c.tag == W + "t" and "et al." in (c.text or "") for c in r):
            continue
        rpr = r.find(W + "rPr")
        if rpr is not None and rpr.find(W + "i") is not None:
            continue  # já em itálico
        itens = []
        for c in r:
            if c.tag == W + "rPr":
                continue
            if c.tag == W + "t" and "et al." in (c.text or ""):
                for ped in re.split(r"(et al\.)", c.text):
                    if not ped:
                        continue
                    t = etree.Element(W + "t")
                    t.text = ped
                    if ped != ped.strip():
                        t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
                    if ped == "et al.":
                        n += 1
                        itens.append(("it", t))
                    else:
                        itens.append(("rom", t))
            elif c.tag == W + "lastRenderedPageBreak":
                itens.append((None, c))
            else:
                itens.append(("rom", c))
        grupos, pendentes = [], []
        for est, el in itens:
            if est is None:
                (grupos[-1][1] if grupos else pendentes).append(el)
                continue
            if not grupos or grupos[-1][0] != est:
                grupos.append([est, []])
            if pendentes:
                grupos[-1][1].extend(pendentes)
                pendentes = []
            grupos[-1][1].append(el)
        if pendentes:
            raise SystemExit(f"run sem texto: {texto(p)[:80]!r}")
        pai = r.getparent()
        pos = pai.index(r)
        novos = []
        for est, els in grupos:
            nr = etree.Element(W + "r", attrib=dict(r.attrib))
            nrpr = _com_italico(rpr) if est == "it" else (copy.deepcopy(rpr) if rpr is not None else None)
            if nrpr is not None:
                nr.append(nrpr)
            for el in els:
                nr.append(el)
            novos.append(nr)
        pai.remove(r)
        for k, nr in enumerate(novos):
            pai.insert(pos + k, nr)
    return n


def main():
    entrada, saida, registro = sys.argv[1], sys.argv[2], sys.argv[3]
    arv = etree.parse(entrada)
    corpo = arv.getroot().find(W + "body")
    ps = list(corpo.iter(W + "p"))
    idx_ref = [i for i, p in enumerate(ps) if texto(p).strip() == "Referências"]
    if not idx_ref or idx_ref[-1] < 0.9 * len(ps):
        raise SystemExit(f"título 'Referências' não encontrado no fim do documento: {idx_ref}")
    ref = idx_ref[-1]
    log = {"versao_enviada": [], "citacoes": [], "et_al_italico": []}

    # 1. alterações do autor no Word, conferidas contra o PDF enviado
    autor = [
        ("Prof. Dr. José Luiz Pereira Brittes", "Prof. Dr. Felipe Wenzel da Silva Tuckmantel",
         lambda t: t.startswith("Prof. Dr. José Luiz Pereira Brittes") and t.endswith("FCA/UNICAMP")),
        ("Prof. Dr. Felipe Wenzel da Silva Tuckmantel", "Prof. Dr. Adauto Lucas da Silva",
         lambda t: t == "Prof. Dr. Felipe Wenzel da Silva TuckmantelFCA/UNICAMP"),
        ("Ao Prof. Dr. Felipe Wenzel da Silva Tuckmantel, por ter aceitado o convite",
         "Aos professores Prof. Dr. Felipe Wenzel da Silva Tuckmantel e Prof Dr. Adauto Lucas da Silva, por terem aceitado o convite",
         lambda t: t.startswith("Ao Prof. Dr. Felipe Wenzel da Silva Tuckmantel, por ter aceitado")),
    ]
    textos = [texto(p) for p in ps[:ref]]
    ja_feito = (textos.count("Prof. Dr. Adauto Lucas da SilvaFCA/UNICAMP") == 1
                and sum(t.startswith(autor[2][1]) for t in textos) == 1
                and not any(t.startswith("Prof. Dr. José Luiz Pereira Brittes") for t in textos))
    if ja_feito:
        log["versao_enviada"].append("as três alterações do Word já estão no arquivo de entrada")
    else:
        # os alvos são fixados antes de trocar: depois da primeira troca, o parágrafo da
        # folha de aprovação que dizia Brittes passa a ter o mesmo texto do seguinte
        alvos = []
        for antigo, novo, teste in autor:
            cand = [p for p in ps[:ref] if teste(texto(p))]
            if len(cand) != 1:
                raise SystemExit(f"alteração do autor: {len(cand)} parágrafos para {antigo!r}")
            alvos.append((cand[0], antigo, novo))
        for p, antigo, novo in alvos:
            antes = texto(p)
            if trocar_em_wt(p, antigo, novo) != 1:
                raise SystemExit(f"troca do autor falhou: {antigo!r}")
            log["versao_enviada"].append({"antes": antes, "depois": texto(p)})

    # 2. chamadas de citação (só antes das Referências)
    trocas = [
        ("van der Molen et al.", "Van der Molen et al.", 2),
        ("van Engelhoven; Kazerooni", "Van Engelhoven; Kazerooni", 6),
        ("de Looze et al.", "De Looze et al.", 1),
        ("de Leva (1996)", "De Leva (1996)", 8),
        ("(suitX, [202-])", "(SuitX, [202-])", 2),
        ("Fonte: adaptada de Mizera et al. (2023), Figura 22, p. 37 do documento B1, com os circuitos",
         "Fonte: adaptada da Figura 22 da EP 3 504 033 B1 (Mizera et al., 2023, p. 37), com os circuitos", 1),
    ]
    for antigo, novo, esperado in trocas:
        n = 0
        for p in ps[:ref]:
            if antigo in texto(p):
                antes = texto(p)
                k = trocar_em_wt(p, antigo, novo)
                n += k
                log["citacoes"].append({"antigo": antigo, "novo": novo, "ocorrencias": k,
                                        "paragrafo_antes": antes, "paragrafo_depois": texto(p)})
        if n != esperado:
            raise SystemExit(f"{antigo!r}: {n} trocas, esperava {esperado}")

    # sobra algum prefixo minúsculo ou suitX em chamada?
    for p in ps[:ref]:
        t = texto(p)
        if re.search(r"\b(van der Molen|van Engelhoven|de Looze|de Leva)\b|\(suitX", t):
            raise SystemExit(f"sobrou chamada com minúscula: {t[:100]!r}")

    total = 0
    for p in ps[:ref]:
        antes = texto(p)
        k = italico_et_al(p)
        if k:
            total += k
            log["et_al_italico"].append({"ocorrencias": k, "paragrafo": antes[:160]})
        if texto(p) != antes:
            raise SystemExit("o itálico mudou o texto do parágrafo")
    if total != 38:
        raise SystemExit(f"et al.: {total} em itálico, esperava 38")
    log["total_et_al_italico"] = total

    arv.write(saida, xml_declaration=True, encoding="UTF-8", standalone=True)
    with open(registro, "w", encoding="utf-8") as f:
        json.dump(log, f, ensure_ascii=False, indent=1)
    print("ok: versão enviada", len(log["versao_enviada"]), "| trocas de chamada",
          sum(x["ocorrencias"] for x in log["citacoes"]), "| et al. em itálico", total)


if __name__ == "__main__":
    main()
