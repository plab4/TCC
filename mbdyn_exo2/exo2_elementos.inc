	# So o exoesqueleto: elastico nos dois regimes e braco do exo.
	# Troca de regime pela geometria: g = (P - A) x (C78 - A). Com g >= 0 o
	# elastico encosta no 78 (regime II). O angulo de transicao nao e imposto.
	driven: EL_REGIME_I, string,
		"(model::xposition(NO_P) - model::xposition(NO_A))*(model::yposition(NO_78) - model::yposition(NO_A)) - (model::yposition(NO_P) - model::yposition(NO_A))*(model::xposition(NO_78) - model::xposition(NO_A)) < 0.",
	joint: EL_REGIME_I, rod,
		NO_TRONCO, position, X_A, Y_A, 0.,
		NO_BRACO, position, X_P, Y_P, 0.,
		L0_I,
		scalar function elastic isotropic, "elastico_I";

	driven: EL_REGIME_II, string,
		"(model::xposition(NO_P) - model::xposition(NO_A))*(model::yposition(NO_78) - model::yposition(NO_A)) - (model::yposition(NO_P) - model::yposition(NO_A))*(model::xposition(NO_78) - model::xposition(NO_A)) >= 0.",
	joint: EL_REGIME_II, rod,
		NO_TRONCO, position, X_A, Y_A, 0.,
		NO_BRACO, position, X_C, Y_C, 0.,
		L0_II,
		scalar function elastic isotropic, "elastico_II";

	body: 4, NO_BRACO, M_EXO, XG_EXO, YG_EXO, 0.,
		diag, J_EXO, J_EXO, J_EXO;
