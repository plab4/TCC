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
