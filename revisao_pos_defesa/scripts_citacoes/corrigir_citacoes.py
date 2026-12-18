"""Corrige as chamadas de citação do TCC conforme a NBR 10520:2023, sobre a versão enviada à biblioteca.

Uso: python3 -I corrigir_citacoes.py <document.xml de entrada> <document.xml de saída> <registro.json>

A entrada é o document.xml da versão superenxuta. O script faz duas coisas, nesta ordem:
1. reproduz as alterações que o autor fez no Word antes de enviar o PDF à biblioteca
   (composição da banca na folha de aprovação e parágrafo dos agradecimentos), com o
   texto exatamente como está no PDF enviado;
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


def italico_et_al(p):
    """Separa cada 'et al.' num run próprio, com w:i e w:iCs; devolve o número de ocorrências."""
    n = 0
    for r in list(p.iter(W + "r")):
        filhos = [c for c in r if c.tag != W + "rPr"]
        if len(filhos) != 1 or filhos[0].tag != W + "t":
            if any(c.tag == W + "t" and "et al." in (c.text or "") for c in filhos):
                raise SystemExit(f"run com 'et al.' e outros elementos: {texto(p)[:80]!r}")
            continue
        s = filhos[0].text or ""
        if "et al." not in s:
            continue
        rpr = r.find(W + "rPr")
        if rpr is not None and rpr.find(W + "i") is not None:
            continue  # já em itálico
        pedacos = re.split(r"(et al\.)", s)
        pai = r.getparent()
        pos = pai.index(r)
        novos = []
        for ped in pedacos:
            if not ped:
                continue
            nr = etree.Element(W + "r")
            for k, v in r.attrib.items():
                nr.set(k, v)
            nrpr = copy.deepcopy(rpr) if rpr is not None else None
            if ped == "et al.":
                n += 1
                if nrpr is None:
                    nrpr = etree.Element(W + "rPr")
                # w:i e w:iCs vêm depois de rStyle, rFonts e b/bCs na ordem do esquema
                ordem = ["rStyle", "rFonts", "b", "bCs"]
                idx = 0
                for i, c in enumerate(nrpr):
                    if etree.QName(c).localname in ordem:
                        idx = i + 1
                ei = etree.Element(W + "i")
                eics = etree.Element(W + "iCs")
                nrpr.insert(idx, ei)
                nrpr.insert(idx + 1, eics)
            if nrpr is not None:
                nr.append(nrpr)
            t = etree.SubElement(nr, W + "t")
            t.text = ped
            if ped != ped.strip():
                t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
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
    # a ordem importa: a segunda troca só pode valer para o parágrafo que ainda diz Tuckmantel
    # antes da primeira troca; por isso os alvos são fixados antes de trocar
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
