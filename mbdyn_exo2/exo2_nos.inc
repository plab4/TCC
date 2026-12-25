begin: nodes;
	structural: NO_TRONCO, static,
		null, eye, null, null;
	structural: NO_BRACO, dynamic,
		null,
		euler, 0., 0., THETA_INICIAL - pi/2.,
		null, null;
	structural: NO_A, dummy, NO_TRONCO, offset, X_A, Y_A, 0., eye;
	structural: NO_P, dummy, NO_BRACO, offset, X_P, Y_P, 0., eye;
	structural: NO_78, dummy, NO_BRACO, offset, X_C, Y_C, 0., eye;
end: nodes;

# F = K*(l - l0) so em tracao. O argumento e a deformacao l/l0 - 1; a faixa
# vai ate 2 porque, fora dos pontos dados, o MBDyn zera a derivada.
scalar function: "elastico_I", multilinear,
	-1., 0.,
	 0., 0.,
	 2., 2.*K_EL*L0_I;
scalar function: "elastico_II", multilinear,
	-1., 0.,
	 0., 0.,
	 2., 2.*K_EL*L0_II;
