	# So o exoesqueleto: braco do exo, articulacao 20, bracadeira e elastico.
	body: 4, NO_EXO, M_EXO, null,
		diag, J_EXO, J_EXO, J_EXO;

	# articulacao 20: o braco do exo gira em relacao a barra 18, fixa no tronco
	joint: JT_ART20, revolute hinge,
		NO_TRONCO, position, null, orientation, eye,
		NO_EXO, position, -XG_EXO, -YG_EXO, 0., orientation, eye;

	# bracadeira 12: o braco e o braco do exo giram juntos em torno de z. So
	# transmite momento, que e o torque que o exo entrega ao braco.
	joint: JT_BRACADEIRA, total joint,
		NO_BRACO,
		NO_EXO,
		orientation constraint, inactive, inactive, active, null;

	# Troca de regime pela geometria: g = (P - A) x (C78 - A). Com g >= 0 o
	# elastico encosta no 78 (regime II). O angulo de transicao nao e imposto.
	driven: EL_REGIME_I, string,
		"(model::xposition(NO_P) - model::xposition(NO_A))*(model::yposition(NO_78) - model::yposition(NO_A)) - (model::yposition(NO_P) - model::yposition(NO_A))*(model::xposition(NO_78) - model::xposition(NO_A)) < 0.",
	joint: EL_REGIME_I, rod,
		NO_TRONCO, position, X_A, Y_A, 0.,
		NO_EXO, position, X_P - XG_EXO, Y_P - YG_EXO, 0.,
		L0_I,
		scalar function elastic isotropic, "elastico_I";

	driven: EL_REGIME_II, string,
		"(model::xposition(NO_P) - model::xposition(NO_A))*(model::yposition(NO_78) - model::yposition(NO_A)) - (model::yposition(NO_P) - model::yposition(NO_A))*(model::xposition(NO_78) - model::xposition(NO_A)) >= 0.",
	joint: EL_REGIME_II, rod,
		NO_TRONCO, position, X_A, Y_A, 0.,
		NO_EXO, position, X_C - XG_EXO, Y_C - YG_EXO, 0.,
		L0_II,
		scalar function elastic isotropic, "elastico_II";
