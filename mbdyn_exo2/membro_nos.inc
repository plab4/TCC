	# Tronco na origem. Cada segmento tem o seu no no centro de massa, com
	# velocidade inicial nula.
	reference: REF_BRACO,
		null,
		euler, 0., 0., THETA_INICIAL - pi/2.,
		null, null;
	structural: NO_TRONCO, static,
		null, eye, null, null;
	structural: NO_BRACO, dynamic,
		reference, REF_BRACO, XG_BRACO, YG_BRACO, 0.,
		reference, REF_BRACO, eye,
		null, null;
	structural: NO_ANTEBRACO, dynamic,
		reference, REF_BRACO, XG_ANTEBRACO, YG_ANTEBRACO, 0.,
		reference, REF_BRACO, eye,
		null, null;
	structural: NO_MAO, dynamic,
		reference, REF_BRACO, XG_MAO, YG_MAO, 0.,
		reference, REF_BRACO, eye,
		null, null;
