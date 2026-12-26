	# Tronco engastado, membro humano (De Leva) e gravidade: valem com e sem exo.
	joint: JT_TRONCO, clamp, NO_TRONCO, node, node;

	# Movimento plano: so Izz entra na dinamica. Ixx e Iyy repetem Izz apenas
	# para preencher a matriz e nao afetam nenhum resultado.
	body: 1, NO_BRACO, M_BRACO, XG_BRACO, YG_BRACO, 0.,
		diag, J_BRACO, J_BRACO, J_BRACO;
	body: 2, NO_BRACO, M_ANTEBRACO, XG_ANTEBRACO, YG_ANTEBRACO, 0.,
		diag, J_ANTEBRACO, J_ANTEBRACO, J_ANTEBRACO;
	body: 3, NO_BRACO, M_MAO, XG_MAO, YG_MAO, 0.,
		diag, J_MAO, J_MAO, J_MAO;

	gravity: uniform, 0., -1., 0., const, FATOR_G*G_ACEL;
