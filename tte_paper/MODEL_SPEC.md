# TTE model specification (revised, v2) — dynamic generalisation of SCS

## 0. Inputs inherited from the SCS paper (Prince, Mirza & Tabassum, 2026, SSRN 7765579)
- Task space Omega = [0,10]^3, x = (x1 intensity, x2 complexity, x3 skill).
- Log cost schedules: ln c_A(x,t) = ln cbar_A(t) + phi x1 + d1 x2 + d2 x3 ; ln c_L(x,t) = ln cbar_L(t) + e0 x1 + e1 x2 + e2 x3.
  Table 5: phi=-0.0767, d1=0.2073, d2=0.1788, e0=0.0628, e1=0.0305, e2=0.0612.
- Automation index R(x) = n.x with n = (phi-e0, d1-e1, d2-e2) = (-0.1395, +0.1768, +0.1176).
- Frontier offset psi(t) = ln(cbar_L(t)/cbar_A(t)). Medium stratum: psi(2023 regime) = -0.4044, psi(Dec-2026 regime) = -0.0969,
  forward drift g = +0.074 / yr (4.5% real wage growth + 3.0% hardware decline). Small = medium - 0.2342, large = medium + 0.2054.
- Historical wage steps (nominal min. wage): 2013 5,300 -> 2018 8,000 -> Dec-2023 12,500 -> Dec-2026 17,000.
  Wage-step-only psi path: psi = -1.2625 (Dec-2013..Dec-2018), -0.8507 (Dec-2018..Dec-2023), -0.4044 (Dec-2023..Dec-2026), -0.0969 at Dec-2026, then +0.074/yr.
- Log cost advantage of automation: Delta(x,t) = ln(c_L/c_A) = psi(t) - R(x).  SCS rule: D = 1[R(x) < psi(t)].
- 12 tasks with (x,y,z), observed adoption (mid-2026, iFactory), female share, workforce share (of 4.20 M; 2.253 M women): see src/scs/data/tasks.csv.

## 1. Fields
- A(x,t) in (0,1): automation share of task x (primary). theta = logit(A) (log-odds), A = Lambda(theta) = 1/(1+e^-theta).
- L(x,t): manual labour density = N(x) (1 - A) (constitutive; N = task labour requirement at zero automation).
- K(x,t): installed automation capital density = k(x) A (constitutive).
- H(x,t): economic health = relative unit-cost saving vs all-manual = A (1 - exp(-Delta)).  (fraction of c_L)

## 2. Static free energy (bounded rationality) -> SCS
V(A; x,t) = -A Delta(x,t) + s [A ln A + (1-A) ln(1-A)]
(= expected log unit cost relative to all-manual, minus s * entropy; s>0 is perception noise / bounded rationality).
V'(A) = -Delta + s ln(A/(1-A)) = s (theta - theta*),  theta*(x,t) = Delta/s = (psi(t) - R(x))/s.
V'' = s/(A(1-A)) >= 4s > 0 -> strictly convex, unique minimiser A* = Lambda((psi - R)/s).
Limit s -> 0: A* -> 1[R < psi]  (exact SCS decision rule / frontier hyperplane). Logit ~ probit: s ~ sigma/1.702.

## 3. Dynamics (Principle of Least Economic Action with dissipation)
Work with deviation phi = theta - theta*. Action and Rayleigh dissipation:
  S = int int [ (m/2) theta_t^2 - (D/2) |grad phi|^2 - (s/2) phi^2 ] dx dt ,   R = (mu/2) theta_t^2
(the quadratic term has the same gradient s(theta-theta*) as V'(A); equivalently overdamped TTE = logistic-mobility gradient flow
 dA/dt = -(A(1-A)/mu) V'(A), i.e. Mansfield/Griliches logistic diffusion.)
Euler-Lagrange with dissipation:
  m theta_tt + mu theta_t - D lap(phi) + s phi = 0,  Neumann BC d_n phi = 0 on boundary of Omega.
Since theta* is affine in x (lap theta* = 0) and psi linear in t (theta*_t = g/s, theta*_tt = 0):
  m phi_tt + mu phi_t - D lap phi + s phi = - mu g / s.        (TTE governing equation; damped Klein-Gordon / telegraph)
Parameters: m (inertia: order lead times, installation pipelines), mu (adjustment friction), D (inter-task technology spillover),
  s (bounded rationality). Derived: tau = mu/s (adoption lag), c = sqrt(D/m) (signal speed), damping rate mu/(2m).
Overdamped limit m -> 0: mu theta_t = D lap phi - s phi  -> uniform: theta_t = -(theta - theta*)/tau.

## 4. Results to prove / check
T1 (static limit): frozen costs => theta -> theta*, A -> Lambda((psi-R)/s); s->0 => SCS hyperplane R = psi.
T2 (energy dissipation, exponential stability, well-posedness): E = int (m/2)phi_t^2 + (D/2)|grad phi|^2 + (s/2)phi^2;
   frozen costs dE/dt = -mu int phi_t^2 <= 0. Modes cos(k.x): m lam^2 + mu lam + (s + D k^2) = 0, Re lam < 0 for all k>=0 (m,mu,s>0).
   Well-posed in H^1 x L^2 (linear damped wave eq., semigroup theory).
T3 (moving frontier, exact lag): psi = psi0 + g t => phi_p = -mu g/s^2 constant, theta_p = (psi(t - tau) - R(x))/s, tau = mu/s.
   Realised adoption front {A = 1/2} = SCS hyperplane R(x) = psi(t - tau); moves along n/|n| at speed v = g/|n|.
   Crossing time t*(x) = t0 + (R(x) - psi0)/g + tau. All solutions converge exponentially to theta_p.
T4 (heterogeneous timing / RBTC gradient): dt*/dx_j = n_j/g; >0 for complexity & skill (RBTC: d1>e1, d2>e2), <0 for intensity.
   If psi(t) -> psi_inf < inf (bounded cost ratio), tasks with R(x) > psi_inf never cross 1/2: permanent labour zone.
   (Corrects draft Thm 6.1: monotone costs alone do NOT guarantee crossing; need psi(t) to exceed R(x).)
T5 (oscillation criterion): mode k underdamped iff mu^2 < 4 m (s + D k^2). Step shock d psi: overshoot iff mu^2 < 4 m s.
   (Replaces draft's alpha^2+beta^2>gamma^2, which came from an algebra error: correct bilinear-potential result is
   Omega^4 = alpha^2+beta^2+gamma^2 and the draft's bilinear potential has an indefinite Hessian => saddle.)
T6 (wave propagation): localized shock in theta* propagates with finite speed c = sqrt(D/m), amplitude damped by e^{-mu t/(2m)};
   effective reach ~ 2 sqrt(D m)/mu.

## 5. Calibration / simulation plan (code)
(a) Uniform-mode ODE per task i (spatial term irrelevant for spatially affine theta*):
    m theta_i'' + mu theta_i' + s (theta_i - theta*_i(t)) = 0, theta*_i(t) = (psi(t) - R_i)/s, psi(t) piecewise (wage steps, then drift).
    Start in equilibrium at 2014.0 under psi=-1.2625. Observation date t_obs = 2026.45 (iFactory June 2026), psi regime = -0.4044.
(b) Fit s and tau (with m small, e.g. m = 0 overdamped baseline) by least squares on logit(A_obs_i) vs model logit(A_i(t_obs)).
    Report s, tau, R^2, RMSE of A, Spearman. Also fit with m>0 grid for sensitivity (m such that zeta = mu/(2 sqrt(m s)) in {0.5, 1, 2}).
(c) Forward simulation 2026.45 -> 2041 under medium stratum baseline: psi jumps to -0.0969 at 2026.92 then +0.074/yr.
    Outputs per task: A_i(t), crossing year (A_i = 0.5), displaced workers DeltaW_i(t) = W_i (A_i(t) - A_i(t_obs))/(1 - A_i(t_obs)),
    W_i = workforce_share_i * 4.20 M (manual workers today), female = female_share_i * DeltaW_i.
    Aggregate displaced total & female in 2031, 2036, 2041; health index H_i = A_i (1 - exp(-Delta_i)); sector H = sum w_i H_i.
    Compare with SCS static exposures (2026: 1.554 M total / 0.621 M women; 2031: 2.436 M / 1.233 M).
(d) Strata small/large (psi offsets) and policy scenarios (Delta psi: duty/TTI exemption +0.1075, grid/BESS +0.0248,
    automation surcharge -0.0593) -> crossing years table.
(e) Step-shock response (Dec-2026 +0.3075) for zeta in {0.5, 1, 2}: overshoot illustration.
(f) 2-D PDE demo on (x2, x3) in [0,10]^2 at x1 = 8: localized technology shock (e.g. AI-vision QC breakthrough, Gaussian bump
    in theta* centred (6.4, 5.4), width 1.0, amplitude +1.0) ; solve m phi_tt + mu phi_t - D lap phi + s phi = forcing with Neumann BC,
    finite differences, show arrival-time map and snapshots; c = sqrt(D/m).
