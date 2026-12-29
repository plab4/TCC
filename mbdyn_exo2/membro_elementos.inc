	# Tronco engastado, membro humano (De Leva) e gravidade: valem com e sem exo.
	joint: JT_TRONCO, clamp, NO_TRONCO, node, node;

	# Massa e inercia de cada segmento no seu centro de massa, que e o proprio
	# no. Movimento plano: so Izz entra na dinamica. Ixx e Iyy repetem Izz
	# apenas para preencher a matriz e nao afetam nenhum resultado.
	body: 1, NO_BRACO, M_BRACO, null,
		diag, J_BRACO, J_BRACO, J_BRACO;
	body: 2, NO_ANTEBRACO, M_ANTEBRACO, null,
		diag, J_ANTEBRACO, J_ANTEBRACO, J_ANTEBRACO;
	body: 3, NO_MAO, M_MAO, null,
		diag, J_MAO, J_MAO, J_MAO;

	# Cotovelo e punho: juntas com angulo relativo imposto. O angulo e zero
	# (membro estendido), a mesma hipotese do modelo estatico; o ultimo "null"
	# de cada junta e esse angulo. O momento de cada junta sai no .jnt.
	joint: JT_COTOVELO, total joint,
		NO_BRACO, position, L_BRACO - XG_BRACO, 0., 0.,
		NO_ANTEBRACO, position, L_BRACO - XG_ANTEBRACO, 0., 0.,
		position constraint, active, active, active, null,
		orientation constraint, active, active, active, null;
	joint: JT_PUNHO, total joint,
		NO_ANTEBRACO, position, L_BRACO + L_ANTEBRACO - XG_ANTEBRACO, 0., 0.,
		NO_MAO, position, L_BRACO + L_ANTEBRACO - XG_MAO, 0., 0.,
		position constraint, active, active, active, null,
		orientation constraint, active, active, active, null;

	gravity: uniform, 0., -1., 0., const, FATOR_G*G_ACEL;
