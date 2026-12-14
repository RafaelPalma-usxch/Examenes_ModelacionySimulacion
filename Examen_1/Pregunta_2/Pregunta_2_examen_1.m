% Parámetros nominales
J_eq = 0.4;
b_eq = 0.08;
r = 0.12;

% Espacio de estados (entrada u, salida omega)
A = -b_eq / J_eq;
B = 1 / J_eq;
C = 1;
D = 0;
sys_ss = ss(A, B, C, D);

% Función de transferencia G(s) = Omega(s)/U(s)
G = tf(1, [J_eq b_eq])
polo = pole(G)
ceros = zero(G)

% Función de transferencia para velocidad lineal V_c(s)/U(s)
G_vc = r * G
%%
den_1 = [J_eq b_eq];

% 1. Criterio de Routh-Hurwitz [a1; a0]
routh_col1 = den_1(:);
if all(routh_col1 > 0)
    disp('Sistema estrictamente estable según Routh-Hurwitz (sin cambios de signo en 1ra columna)');
elseif any(routh_col1 == 0) && all(routh_col1 >= 0)
    disp('Sistema marginalmente estable según Routh-Hurwitz');
else
    disp('Sistema inestable según Routh-Hurwitz (hay cambio de signo)');
end

% 2. Verificación por ubicación de polos
f = roots(den_1);
disp('Polo en lazo abierto:'); disp(f);

% 3. Parámetros de respuesta temporal en lazo abierto
tau = J_eq / b_eq;          % 5 s
ts_2pct = 4 * tau;          % 20 s
K_dc = 1 / b_eq;            % 12.5 rad/(N*m*s)
fprintf('tau = %.2f s | ts(2%%) = %.2f s | Ganancia DC = %.2f\n', tau, ts_2pct, K_dc);