	# Braco do exo no seu centro de massa. O pino P e o elemento 78 sao pontos
	# do braco do exo; a ancoragem A fica na barra 18, fixa no tronco.
	structural: NO_EXO, dynamic,
		reference, REF_BRACO, XG_EXO, YG_EXO, 0.,
		reference, REF_BRACO, eye,
		null, null;
	structural: NO_A, dummy, NO_TRONCO, offset, X_A, Y_A, 0., eye;
	structural: NO_P, dummy, NO_EXO, offset, X_P - XG_EXO, Y_P - YG_EXO, 0., eye;
	structural: NO_78, dummy, NO_EXO, offset, X_C - XG_EXO, Y_C - YG_EXO, 0., eye;
