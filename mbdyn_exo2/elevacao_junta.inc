	# ombro com theta(t) imposto. O momento z desta junta e o torque
	# que o ombro precisa fazer, com sinal trocado.
	joint: JT_OMBRO, total joint,
		NO_TRONCO, position, null,
		NO_BRACO, position, -XG_BRACO, 0., 0.,
		position constraint, active, active, active, null,
		orientation constraint, active, active, active,
			single, 0., 0., 1., string,
			"-pi/2. + THETA_ALVO*pi/180.*((sramp(Time - T_PARTIDA, T_MOV)/T_MOV)^3*(10. - 15.*(sramp(Time - T_PARTIDA, T_MOV)/T_MOV) + 6.*(sramp(Time - T_PARTIDA, T_MOV)/T_MOV)^2) - (sramp(Time - T_PARTIDA - T_MOV - T_ESPERA, T_MOV)/T_MOV)^3*(10. - 15.*(sramp(Time - T_PARTIDA - T_MOV - T_ESPERA, T_MOV)/T_MOV) + 6.*(sramp(Time - T_PARTIDA - T_MOV - T_ESPERA, T_MOV)/T_MOV)^2))";
