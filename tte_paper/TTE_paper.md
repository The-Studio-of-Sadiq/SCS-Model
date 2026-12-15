---
title: "The Task-Technology Equilibrium (TTE) Model: A Dissipative Field Framework for the Dynamics of Labour, Automation and Capital over Task Space, with Calibration to Bangladesh's Ready-Made Garment Industry"
---

**Golam Kuadir Khan Prince**

Department of Electrical and Electronic Engineering, Hajee Mohammad Danesh Science and Technology University, Dinajpur-5200, Bangladesh

Corresponding author: golamkuadirkhanprince@gmail.com

Working paper, December 2026

# Abstract

Task-based theories of automation explain *which* tasks machines take over but are silent on *when* and *how fast*. The Static Cost Substitution (SCS) model of Prince, Tabassum and Jahan (2026) derives the automation frontier of Bangladesh's ready-made garment (RMG) industry as a hyperplane in a three-dimensional task space of intensity, complexity and skill, but it is a snapshot. This paper develops the Task-Technology Equilibrium (TTE) model, its dynamic generalisation. TTE treats the automation share of every task as a field over task space and derives its evolution from a Principle of Least Economic Action with dissipation: a Lagrangian density whose kinetic terms encode the inertia of investment pipelines, whose gradient term encodes technology spillovers between neighbouring tasks, and whose potential is the bounded-rationality free energy of the SCS cost comparison, together with a Rayleigh dissipation function for adjustment frictions. The Euler–Lagrange equation is a damped Klein–Gordon (telegraph) equation in the log-odds of automation. We prove that (i) its stationary state is exactly the logit form of the SCS adoption rule, which collapses to the SCS frontier hyperplane in the zero-noise limit; (ii) the system is well posed and exponentially stable, with an energy functional that dissipates at a rate set by adjustment friction; (iii) under trending costs the realised adoption front is the SCS hyperplane displaced in time by a closed-form lead or lag and moves through task space at speed $g/\lVert n\rVert$; (iv) automation timing rises with complexity and skill and falls with intensity, and tasks above the long-run cost ratio are never automated; (v) adjustment overshoots if and only if inertia dominates friction, $\mu^2<4ms$; and (vi) localised technology shocks propagate across task space at the finite speed $\sqrt{D/m}$. We calibrate TTE to the 12-task SCS dataset. Observed 2026 adoption is consistent with forward-looking firms that average cost advantages over a planning horizon (logit $R^2=0.80$; Spearman $\rho=0.78$), and adoption runs about 3.2 years of cost drift ahead of the myopic SCS frontier, largely anticipating the December 2026 minimum-wage revision. Under the baseline path, 1.16 million workers' worth of manual task volume is automated by 2031 (0.59 million women) and 2.70 million by 2041 (1.40 million women, about 62% of the female RMG workforce, at constant output). Laser washing crosses majority automation in 2031, AI vision quality control in 2038, and complex multi-panel sewing and custom draping remain majority-manual beyond 2041. The sector's economic-health index follows a J-curve that turns positive around 2029. We state six falsifiable predictions and the parameters that remain unidentified from current data.

**Keywords:** task-based automation; automation frontier; field theory; least action; Rayleigh dissipation; technology diffusion; adjustment costs; bounded rationality; Bangladesh; ready-made garments; labour displacement; econophysics

**JEL codes:** J23, J24, O33, O14, C61, L67

# 1. Introduction

How technological change redistributes work across tasks is one of the central questions of contemporary economics. The dominant frameworks (routine-biased technical change (Autor, Levy and Murnane, 2003; Autor and Dorn, 2013; Goos, Manning and Salomons, 2014) and the task-based model of Acemoglu and Restrepo (2018, 2019)) explain which tasks are exposed to automation by comparing the cost or comparative advantage of machines and workers task by task. They are, however, essentially static. They identify where the boundary between automated and manual tasks lies at a point in time, but not the path the economy takes when that boundary moves, how quickly adoption follows a change in costs, or how a technological breakthrough in one task spills over to its neighbours.

The Static Cost Substitution (SCS) model (Prince, Tabassum and Jahan, 2026) brought this task-based logic to a developing-country manufacturing sector. It places each production task of Bangladesh's ready-made garment (RMG) industry at a point of a task space $\Omega=[0,10]^3$ (intensity, complexity, skill), specifies exponential task-level cost schedules for automated and manual execution that include developing-country frictions (import duties, captive diesel backup, infrastructure upgrades, training), and shows that the automation frontier is a hyperplane whose normal vector $n=(-0.1395,\,+0.1768,\,+0.1176)$ and time-varying offset $\psi(t)$ follow directly from estimated cost parameters. Calibrated to 12 canonical tasks and three factory-size strata, SCS predicts the historical diffusion sequence with a Spearman correlation of 0.85 and finds that the December 2026 minimum-wage revision places 6 of 12 tasks, employing 1.55 million workers, below the medium-factory frontier. SCS is explicitly static. Its authors reserve dynamics for a companion framework (Prince, Tabassum and Jahan, 2026, Section 7.4), and this paper supplies it.

The Task-Technology Equilibrium (TTE) model presented here is that dynamic framework. Its starting idea is that an economy is better described as a *field* (a continuously evolving distribution of automation, labour and capital over the space of tasks) than as a collection of independent static optimisation problems. The idea is not a metaphor. We write down an action functional over task space and time, derive the governing equations by the calculus of variations, and prove what the equations imply. Four features distinguish TTE from both the static task literature and from earlier physics-inspired economics.

1. **It nests SCS exactly.** The potential in the TTE Lagrangian is the bounded-rationality free energy of the SCS cost comparison. Its minimiser is the logit version of the SCS adoption rule, which converges to the SCS frontier hyperplane as perception noise vanishes (Theorem 1). Every SCS result is recovered as the static limit of TTE.
2. **It is dissipative, and therefore convergent.** Adjustment costs in economics are real resource losses (hiring and firing, installation, reorganisation; Lucas, 1967; Gould, 1968; Hamermesh and Pfann, 1996). We encode them with a Rayleigh dissipation function, as in classical mechanics with friction (Goldstein, Poole and Safko, 2002). The resulting system has a Lyapunov energy that decreases over time, so the economy converges to the SCS configuration rather than oscillating around it forever (Theorem 2).
3. **It yields closed-form dynamics.** Because the SCS cost index is affine in task coordinates, the governing equation reduces to a damped Klein–Gordon (telegraph) equation with an exact moving solution. The realised adoption front is the SCS hyperplane shifted in time by a computable lead or lag (Theorem 3). The model makes predictions about timing, speed, overshooting and spillover propagation (Theorems 4–6) that static models cannot make.
4. **It is calibrated and falsifiable.** We estimate its identified parameters from the public SCS calibration dataset and replication package (`scs-model` v0.1.0), report what the data cannot identify, and project task-level adoption, displacement and gender exposure to 2041.

The calibration delivers a substantive empirical finding. A purely myopic, lagged-response version of the model is rejected by the 2026 cross-section of adoption rates. Bangladeshi garment factories adopt automation as if costs were already 0.24 log points more favourable to machines than current wages imply, which is about 3.2 years of the projected cost drift. This is the behaviour expected of forward-looking investors who compare cost streams over a machine's working life and who anticipated the December 2026 wage revision. TTE accommodates this through a planning horizon in the potential, and the resulting model fits the cross-section markedly better (AIC $-7.6$ against $-5.8$).

The rest of the paper is organised as follows. Section 2 positions TTE in the literature. Section 3 develops the model. Section 4 states and proves the main theorems. Section 5 describes calibration and identification. Section 6 reports the dynamic results for the Bangladesh RMG sector. Section 7 lists falsifiable predictions. Section 8 discusses policy implications, limitations and extensions, and Section 9 concludes. Appendix A collects proofs, Appendix B documents the numerical methods, and Appendix C explains why the conservative bilinear formulation of an earlier draft of this paper was abandoned.

# 2. Related Literature and Positioning

**Task-based models and polarisation.** Autor, Levy and Murnane (2003) classify tasks by routine content and show that computerisation substitutes for codifiable tasks. Acemoglu and Autor (2011) formalise the assignment of tasks to skill groups and capital, and Acemoglu and Restrepo (2018, 2019, 2020) separate displacement from reinstatement effects and estimate the employment effects of robots. Goos, Manning and Salomons (2014) and Autor and Dorn (2013) document job polarisation. These models are static or comparative-static. They do not specify the adjustment path between equilibria.

**Technology diffusion.** The S-shaped diffusion of new technologies is classic (Griliches, 1957; Mansfield, 1961; Bass, 1969; Geroski, 2000), and adoption lags across countries are long and heterogeneous (Comin and Hobijn, 2010). In logistic diffusion models, the adoption speed is proportional to the product of adopters and non-adopters. We show that the overdamped limit of TTE is exactly a logistic diffusion law in which the target adoption level is set by the SCS cost comparison (Section 3.5). TTE thus supplies a cost-based, task-resolved micro-foundation for diffusion curves.

**Adjustment costs and investment.** Convex adjustment costs make factor demand sluggish (Lucas, 1967; Gould, 1968; Hamermesh and Pfann, 1996; Hall, 2004), while irreversibility and uncertainty generate option values that delay or accelerate investment (Abel and Eberly, 1994; Dixit and Pindyck, 1994). TTE's inertia ($m$) and friction ($\mu$) parameters are the field-theoretic counterparts of these costs.

**Discrete choice and bounded rationality.** The logit adoption rule arises from random-utility maximisation (McFadden, 1974) and equivalently from minimising expected cost minus an entropy term (Anderson, de Palma and Thisse, 1992; Mattsson and Weibull, 2002). We use the second representation as the TTE potential. SCS uses a probit rule, and the two are numerically close after rescaling (Amemiya, 1981).

**Econophysics.** Mantegna and Stanley (1995, 2000) and Kleinert (2009) showed that statistical-physics and path-integral tools yield insights into financial markets, and Farmer and Foley (2009) argued for richer dynamical modelling of the economy. Much of this work concerns asset prices. TTE applies variational field theory to production and labour, and it differs from much of the econophysics literature in one key respect: its Lagrangian is built from an economically interpreted cost structure (the SCS cost functions) and is calibrated to sector data, rather than borrowed from physics by analogy.

**Bangladesh RMG automation.** Institutional studies document employment losses from technological upgrading (BLF, BRAC University and Solidaridad, 2025), a declining female share of the workforce (BRAC University, ETI Bangladesh and GIZ, 2023) and a risk of large female job losses by 2041 (CPD, 2026). SCS (Prince, Tabassum and Jahan, 2026) is, to our knowledge, the first formal task-level cost frontier for the sector. TTE adds time to it.

**Table 1. Positioning of TTE relative to closely related frameworks.**

| Framework | Unit of analysis | Static or dynamic | Timing of adoption | Spillovers across tasks | Developing-country costs |
|---|---|---|---|---|---|
| Autor, Levy and Murnane (2003) | Occupation | Static | No | No | No |
| Acemoglu and Restrepo (2018, 2019) | Task continuum | Comparative static | No | No | No |
| Logistic diffusion (Griliches; Mansfield; Bass) | Technology | Dynamic | Yes (fitted) | No | No |
| SCS (Prince, Tabassum and Jahan, 2026) | Task in $\Omega\subset\mathbb{R}^3$ | Static (comparative statics in $t$) | Threshold year only | No | Yes |
| **TTE (this paper)** | **Field over $\Omega\times\mathbb{R}_{\ge 0}$** | **Dynamic (variational)** | **Yes, closed form** | **Yes (finite speed)** | **Yes (inherits SCS)** |

# 3. The TTE Model

## 3.1 Task space and SCS primitives

Production is decomposed into tasks. A task is a point $x=(x_1,x_2,x_3)$ of the compact task space $\Omega=[0,10]^3$, where $x_1$ is task intensity (repetition rate and throughput pace), $x_2$ is task complexity (decision steps, sensitivity to fabric and style variation, frequency of exceptions) and $x_3$ is the skill requirement (training and tactile or software proficiency). These are the coordinates of SCS, and the 12 calibrated RMG tasks of SCS are points of $\Omega$ (Table 3 below).

Following SCS, the per-hour costs of automated and manual execution of task $x$ at time $t$ are

$$c_A(x,t)=\bar c_A(t)\,e^{\phi x_1+\delta_1x_2+\delta_2x_3},\qquad c_L(x,t)=\bar c_L(t)\,e^{\eta_0x_1+\eta_1x_2+\eta_2x_3},\qquad (1)$$

with SCS estimates $\phi=-0.0767$, $\delta_1=0.2073$, $\delta_2=0.1788$, $\eta_0=0.0628$, $\eta_1=0.0305$ and $\eta_2=0.0612$ (Prince, Tabassum and Jahan, 2026, Table 5). The log cost advantage of automation is therefore

$$\Delta(x,t)\equiv\ln\frac{c_L(x,t)}{c_A(x,t)}=\psi(t)-R(x),\qquad R(x)=n\cdot x,\qquad \psi(t)=\ln\frac{\bar c_L(t)}{\bar c_A(t)},\qquad (2)$$

where $n=(\phi-\eta_0,\ \delta_1-\eta_1,\ \delta_2-\eta_2)=(-0.1395,\ 0.1768,\ 0.1176)$ is the normal vector of the SCS automation frontier and $\psi(t)$ is its offset. The SCS decision rule is $D(x,t)=\mathbf{1}[R(x)<\psi(t)]$. The frontier is the hyperplane $R(x)=\psi(t)$. Because the routine-biased conditions $\delta_1>\eta_1$ and $\delta_2>\eta_2$ hold, complexity and skill raise $R$ and protect tasks, while intensity lowers $R$ and exposes them.

For the medium-factory stratum, SCS reports $\psi=-0.4044$ under the 2023 minimum wage (BDT 12,500) and $\psi=-0.0969$ under the December 2026 structure (BDT 17,000), and projects a drift of $g=d\psi/dt=+0.074$ per year thereafter (4.5% real wage growth and a 3.0% annual hardware cost decline). Small factories sit $0.2342$ log points below and large factories $0.2054$ above the medium offset.

## 3.2 The four fields

The state of the sector at time $t$ is described by four fields on $\Omega$.

**Table 2. The fields of the TTE model.**

| Field | Name | Definition | Units | Role |
|---|---|---|---|---|
| $A(x,t)\in(0,1)$ | Automation density | Share of task $x$'s output executed by machines; $\theta=\ln[A/(1-A)]$ is its log-odds | dimensionless | Primary dynamical field |
| $L(x,t)$ | Labour density | Manual workers per unit task volume, $L=N(x)\,[1-A(x,t)]$ | workers | Constitutive (determined by $A$) |
| $K(x,t)$ | Capital density | Installed automation capital, $K=k(x)\,A(x,t)$ | USD | Constitutive (determined by $A$) |
| $H(x,t)$ | Economic health | Relative unit-cost saving against all-manual execution, $H=A\,(1-e^{-\Delta})$ | share of $c_L$ | Constitutive (determined by $A$ and costs) |

Here $N(x)$ is the labour requirement of task $x$ at zero automation and $k(x)$ is the capital requirement of fully automated execution. The economic-health field measures the cost advantage the sector actually realises at task $x$. It is positive when automation is concentrated where machines are cheaper, and negative when firms automate tasks that are not yet cost-justified at current prices. Aggregates are integrals or task-weighted sums, for example sector health $\mathcal{H}(t)=\sum_i w_i H(x_i,t)$ with workforce weights $w_i$.

Making $A$ the single primary field and tying $L$, $K$ and $H$ to it through constitutive relations is a deliberate modelling choice. An earlier draft of this paper treated all four as independent dynamical fields coupled by a bilinear potential. As Appendix C shows, that system has no stable equilibrium. In the present formulation each field keeps its economic meaning and the dynamics are well posed.

## 3.3 The static potential: bounded-rationality free energy

Firms observe costs with noise and do not switch tasks wholesale at cost parity. Following the free-energy representation of logit choice (Anderson, de Palma and Thisse, 1992; Mattsson and Weibull, 2002), define for each task the potential

$$V(A;x,t)=-A\,\Delta(x,t)+s\,\big[A\ln A+(1-A)\ln(1-A)\big],\qquad s>0.\qquad (3)$$

The first term is the expected log unit cost relative to all-manual execution, $A\ln c_A+(1-A)\ln c_L-\ln c_L=-A\Delta$, when $A$ is read as the probability (or population share) of automated execution. The second term is $-s$ times the binary entropy, which penalises extreme allocations. The parameter $s$ measures bounded rationality, or perception noise, in units of log cost. Its derivatives are

$$V'(A)=-\Delta+s\ln\frac{A}{1-A}=s\,(\theta-\theta^*),\qquad \theta^*(x,t)=\frac{\psi(t)-R(x)}{s},\qquad V''(A)=\frac{s}{A(1-A)}\ \ge\ 4s.\qquad (4)$$

$V$ is strictly convex on $(0,1)$. Its unique minimiser is the logit adoption rule $A^*=\Lambda(\theta^*)=\big[1+e^{-(\psi-R)/s}\big]^{-1}$.

## 3.4 The Principle of Least Economic Action with dissipation

**Principle 1 (task decomposition).** Output is produced by tasks distributed over $\Omega$, and the unit of economic decision is the task.

**Principle 2 (least economic action with dissipation).** The automation field evolves so that the economic action is stationary, subject to the generalised forces of adjustment friction. Formally, with deviation field $\varphi=\theta-\theta^*$, the action and Rayleigh dissipation function are

$$S[\theta]=\int_0^T\!\!\int_\Omega\Big[\tfrac{m}{2}\,\theta_t^2-\tfrac{D}{2}\,\lvert\nabla\varphi\rvert^2-\tfrac{s}{2}\,\varphi^2\Big]\,dx\,dt,\qquad \mathcal{R}=\int_\Omega\tfrac{\mu}{2}\,\theta_t^2\,dx,\qquad (5)$$

and the evolution satisfies the Euler–Lagrange–Rayleigh equation $\dfrac{\delta S}{\delta\theta}=\dfrac{\partial\mathcal{R}}{\partial\theta_t}$.

Each term has an economic interpretation.

- **Inertia, $\tfrac{m}{2}\theta_t^2$.** Changing the automation share quickly is costly because orders, letters of credit, shipping and commissioning of imported machinery form a pipeline. A rate of change, once established, persists. Here $m$ is measured in log-cost × year².
- **Spillovers, $\tfrac{D}{2}\lvert\nabla\varphi\rvert^2$.** Technical knowledge, supplier networks and trained technicians are shared between neighbouring tasks, so adoption shocks at one task diffuse to tasks with similar intensity, complexity and skill. The term acts on deviations from cost-justified adoption. Since $\theta^*$ is affine in $x$, spillovers do not distort the cost-justified profile itself.
- **Misallocation potential, $\tfrac{s}{2}\varphi^2$.** This term penalises deviations from the cost-justified log-odds. Its gradient, $s(\theta-\theta^*)$, coincides exactly with the marginal free energy $V'(A)$ of (4), so the potential has the same unique minimiser and the same first-order condition as the SCS free energy.
- **Friction, $\mathcal{R}$.** Hiring, firing, retraining and line reorganisation dissipate resources in proportion to the speed of change (Hamermesh and Pfann, 1996). $\mu$ is measured in log-cost × year.

Two remarks. First, Hamilton's principle asserts stationarity of the action, not its minimisation, and the action of a dissipative system is not a cost to be minimised. The economic content of Principle 2 lies in the equations it generates and in the dissipation identity of Theorem 2, which guarantees convergence to the cost-justified configuration. Second, the variational form is a compact way to encode inertia, spillovers and friction consistently. The same equation can be motivated as the local linear–quadratic approximation of a firm's adjustment problem with quadratic adjustment costs (Lucas, 1967; Gould, 1968).

## 3.5 The TTE governing equation

Applying the Euler–Lagrange–Rayleigh operator to (5), with the natural boundary condition $\partial_\nu\varphi=0$ on $\partial\Omega$, gives

$$m\,\theta_{tt}+\mu\,\theta_t-D\,\nabla^2\varphi+s\,\varphi=0.\qquad (6)$$

Write $\theta=\theta^*+\varphi$. Because $\theta^*$ is affine in $x$ ($\nabla^2\theta^*=0$), (6) becomes the forced damped Klein–Gordon (telegraph) equation

$$m\,\varphi_{tt}+\mu\,\varphi_t-D\,\nabla^2\varphi+s\,\varphi=-m\,\theta^*_{tt}-\mu\,\theta^*_t.\qquad (7)$$

When $\psi(t)=\psi_0+gt$ is linear, $\theta^*_t=g/s$ and $\theta^*_{tt}=0$, so the forcing is the constant $-\mu g/s$. A trending cost ratio thus acts on the deviation field like a steady wind against which adjustment friction must work.

**Overdamped limit and logistic diffusion.** When inertia is negligible ($m\to0$) and the profile is spatially uniform, (6) reduces to $\theta_t=-(\theta-\theta^*)/\tau$ with $\tau=\mu/s$. Using $A_t=A(1-A)\theta_t$ and (4),

$$A_t=-\frac{A(1-A)}{\mu}\,V'(A)=\frac{s}{\mu}\,A(1-A)\,\big(\theta^*-\theta\big),\qquad (8)$$

a logistic diffusion law in which the speed of adoption is proportional to adopters times non-adopters (Griliches, 1957; Mansfield, 1961) and the target is set by the SCS cost comparison. TTE thus generalises the classical diffusion curve in two directions: the target moves with costs, and the field is resolved over task space.

**Derived quantities.** Three combinations of parameters govern the dynamics: the adoption time constant $\tau=\mu/s$, the signal speed of spillovers $c=\sqrt{D/m}$, and the damping ratio $\zeta=\mu/(2\sqrt{ms})$.

## 3.6 Forward-looking target: the planning horizon

Automation is an investment. A machine bought today operates for years (SCS amortises over $\bar T=7$ years), so a rational investor compares cost streams over its working life rather than today's costs alone. We therefore allow the target to depend on the average cost advantage over a planning horizon $h\ge0$:

$$\theta^*_h(x,t)=\frac{\psi_h(t)-R(x)}{s},\qquad \psi_h(t)=\frac{1}{h}\int_t^{t+h}\psi(u)\,du\quad(h>0),\qquad \psi_0\equiv\psi.\qquad (9)$$

With perfect foresight of the cost path, $\psi_h$ incorporates announced wage revisions before they take effect. For a linear path, $\psi_h(t)=\psi(t+h/2)$. The myopic SCS comparison is the special case $h=0$. The horizon enters only through $\theta^*$, so all theorems below hold with $\psi$ replaced by $\psi_h$.

## 3.7 Parameters

**Table 3. TTE parameters, units and sources.**

| Symbol | Meaning | Units | Value / source |
|---|---|---|---|
| $n$ | Frontier normal vector | log cost per task unit | $(-0.1395, 0.1768, 0.1176)$, SCS Table 5 |
| $\psi(t)$ | Frontier offset, medium stratum | log cost | $-1.2625$ (2014–18), $-0.8507$ (2019–23), $-0.4044$ (2024–26), $-0.0969$ (Dec 2026), then $+0.074$/yr; SCS and wage gazettes |
| $s$ | Bounded rationality (logit scale) | log cost | estimated (Section 5) |
| $h$ | Planning horizon | years | estimated (Section 5) |
| $\tau=\mu/s$ | Adoption time constant | years | fixed at 1.0 (sensitivity 0.5–2.0) |
| $\zeta=\mu/(2\sqrt{ms})$ | Damping ratio | dimensionless | overdamped baseline; sensitivity 0.5–2 |
| $c=\sqrt{D/m}$ | Spillover signal speed | task units per year | illustrative, 1.0 |
| $W_i$ | Manual workers in task $i$ | workers | workforce share × 4.20 million; SCS |
| $f_i$ | Female share of task $i$ | share | SCS Table 3 |

The historical offsets before 2023 are reconstructed from the SCS 2023 value by stepping back through the statutory minimum-wage revisions (BDT 5,300 in 2013, 8,000 in 2018, 12,500 in 2023, 17,000 in 2026), using the same wage-step convention SCS uses for its 2023–2026 shift ($\ln(17{,}000/12{,}500)=0.3075$).

# 4. Theoretical Results

All results are stated for the medium stratum. Other strata shift $\psi$ by a constant. Proofs not given in full here are in Appendix A.

**Theorem 1 (static limit: TTE nests SCS).** If costs are frozen ($\psi$ constant), every solution of (6) with finite energy converges to $\theta=\theta^*$, that is, to the logit adoption field

$$A_\infty(x)=\Lambda\!\Big(\frac{\psi-R(x)}{s}\Big).\qquad (10)$$

As $s\to0^+$, $A_\infty(x)\to1$ for $R(x)<\psi$ and $A_\infty(x)\to0$ for $R(x)>\psi$, with $A_\infty=\tfrac12$ on the hyperplane $R(x)=\psi$: this is the SCS decision rule $D=\mathbf{1}[R<\psi]$ and the SCS automation frontier. For finite $s$, (10) is the logit counterpart of the SCS probit rule $P(D=1)=\Phi((\psi-R)/\sigma)$, with $s\approx\sigma/1.7$ under the usual logit–probit scaling (Amemiya, 1981).

*Proof.* Convergence follows from Theorem 2. The limit follows because $\Lambda(z/s)\to\mathbf{1}[z>0]$ pointwise for $z\neq0$ and $\Lambda(0)=\tfrac12$. ∎

**Theorem 2 (well-posedness, dissipation and exponential stability).** Let $\Omega$ be a bounded Lipschitz domain, $m,\mu,s>0$ and $D\ge0$, and let costs be frozen. For initial data $(\varphi,\varphi_t)(0)\in H^1(\Omega)\times L^2(\Omega)$, (7) with $\partial_\nu\varphi=0$ has a unique solution $\varphi\in C([0,\infty);H^1)\cap C^1([0,\infty);L^2)$. The energy

$$E(t)=\int_\Omega\Big[\tfrac{m}{2}\varphi_t^2+\tfrac{D}{2}\lvert\nabla\varphi\rvert^2+\tfrac{s}{2}\varphi^2\Big]dx\qquad (11)$$

satisfies $\dfrac{dE}{dt}=-\mu\displaystyle\int_\Omega\varphi_t^2\,dx\le0$, and $E(t)\le C\,E(0)\,e^{-2\gamma t}$ with $\gamma>0$ given by the slowest modal decay rate. In the Neumann eigenbasis $-\nabla^2 e_k=\kappa_k e_k$, $\kappa_k\ge0$, each mode obeys $m\lambda^2+\mu\lambda+(s+D\kappa_k)=0$, whose roots all have negative real part.

*Proof sketch.* (7) is a linear damped wave equation with a positive zeroth-order term, so existence and uniqueness follow from standard semigroup theory (Pazy, 1983; Evans, 2010). Multiplying (7) (homogeneous when costs are frozen) by $\varphi_t$, integrating over $\Omega$ and using $\partial_\nu\varphi=0$ gives the dissipation identity. The modal polynomial has positive coefficients, so by the Routh–Hurwitz criterion both roots lie in the open left half-plane. Because $\kappa_k\ge0$ and $s>0$, the decay rate is bounded away from zero uniformly in $k$, which yields exponential decay. ∎

*Remark (time-varying costs).* When $\theta^*$ moves, the forcing in (7) adds a work term: for linear $\psi$, $dE/dt=-\mu\int\varphi_t^2\,dx-(\mu g/s)\int\varphi_t\,dx$. Energy is then not monotone, and the relevant attractor is the moving solution of Theorem 3.

**Theorem 3 (moving frontier and closed-form lead or lag).** Let $\psi(t)=\psi_0+gt$ with $g>0$ and planning horizon $h\ge0$. Equation (7) has the exact particular solution $\varphi_p=-\mu g/s^2$, so that

$$\theta_p(x,t)=\frac{\psi\big(t+\ell\big)-R(x)}{s},\qquad \ell=\frac{h}{2}-\tau,\qquad \tau=\frac{\mu}{s},\qquad (12)$$

and every solution converges exponentially to $\theta_p$. The realised adoption front $\{A=\tfrac12\}$ of $\theta_p$ is the SCS hyperplane $R(x)=\psi(t+\ell)$. It moves along $n/\lVert n\rVert$ at speed

$$v=\frac{g}{\lVert n\rVert}=\frac{0.074}{0.2541}=0.291\ \text{task units per year},\qquad (13)$$

and task $x$ crosses majority automation at

$$t^*(x)=t_0+\frac{R(x)-\psi_0}{g}-\ell.\qquad (14)$$

*Proof.* Substituting a constant $\varphi$ into (7) with forcing $-\mu g/s$ gives $s\varphi_p=-\mu g/s$. With the horizon, $\theta^*_h=(\psi(t+h/2)-R)/s$, and $\theta_p=\theta^*_h-\mu g/s^2=(\psi(t+h/2)-g\tau-R)/s=(\psi(t+h/2-\tau)-R)/s$. The difference between any solution and $\theta_p$ solves the homogeneous equation, which decays exponentially by Theorem 2. Setting $\theta_p=0$ gives the front and (14). The speed follows because $R$ changes at rate $\lVert n\rVert$ per unit distance along $n/\lVert n\rVert$. ∎

Friction makes adoption *lag* the cost frontier by $\tau$. Foresight makes it *lead* by $h/2$. The data can tell which effect dominates (Section 5). Equation (14) describes the attracting solution: a particular trajectory with transients crosses at a slightly different time, by an amount that decays exponentially.

**Theorem 4 (heterogeneous timing and the permanent labour zone).** Along the attracting solution, $\partial t^*/\partial x_j=n_j/g$. Under the routine-biased conditions $\delta_1>\eta_1$, $\delta_2>\eta_2$ (both confirmed by SCS at $p<0.001$), automation timing increases with complexity ($+2.39$ years per unit) and skill ($+1.59$ years per unit), and decreases with intensity ($-1.89$ years per unit). If instead $\psi(t)$ increases to a finite limit $\psi_\infty$, tasks with $R(x)>\psi_\infty$ never reach majority automation: they form a permanent labour zone.

*Proof.* Differentiate (14). For the second part, $\theta_p<0$ whenever $R(x)>\psi_\infty\ge\psi(t+\ell)$. ∎

*Remark.* Theorem 4 corrects a common misstatement, made also in our earlier draft: strictly rising labour costs and strictly falling automation costs do **not** by themselves guarantee that a cost crossing ever happens. The cost gap may shrink towards a positive limit. A crossing requires the cost ratio to actually exceed $e^{R(x)}$ at some finite time, which is Assumption (A) of SCS. Because intensity enters with a negative sign, displacement in the RMG task space is a gradient rather than strict polarisation. Low-skill tasks of *low* intensity can stay manual alongside high-skill ones, so a U-shape across the skill distribution is possible but not guaranteed.

**Theorem 5 (oscillation criterion).** Mode $k$ is underdamped if and only if $\mu^2<4m(s+D\kappa_k)$. For a spatially uniform step in the cost ratio (for example a minimum-wage revision $\Delta\psi$), $\theta$ overshoots its new equilibrium if and only if $\zeta<1$, that is $\mu^2<4ms$, and the fractional overshoot of $\theta$ is $\exp\!\big(-\pi\zeta/\sqrt{1-\zeta^2}\big)$.

*Proof.* The modal polynomial has complex roots if and only if its discriminant $\mu^2-4m(s+D\kappa_k)$ is negative. A uniform step in $\theta^*$ leaves $\theta$ continuous ($\varphi$ jumps by $-\Delta\psi/s$, $\varphi_t=0$) and excites only the $k=0$ mode, whose normalised step response is the standard second-order response. ∎

Underdamped sectors over-automate after a cost shock and then partly reverse. Short-wavelength (localised) disturbances are more oscillatory than sector-wide ones. Because $A=\Lambda(\theta)$ is nonlinear, the overshoot of the automation *share* is smaller than that of $\theta$ near saturation. This criterion replaces the condition $\alpha^2+\beta^2>\gamma^2$ of our earlier draft, which resulted from an algebraic error (Appendix C).

**Theorem 6 (finite-speed propagation of technology shocks).** For $m>0$ and $D>0$, the principal part of (7) is the wave operator $m\partial_t^2-D\nabla^2$, and solutions have finite speed of propagation $c=\sqrt{D/m}$. A disturbance (a localised change in $\theta^*$, such as a task-specific technological breakthrough or subsidy) supported in a ball $B_r(x_0)$ at $t=0$ cannot affect tasks outside $B_{r+ct}(x_0)$ at time $t$ (Courant and Hilbert, 1962; Evans, 2010). The damping and $s\varphi$ terms do not change the propagation speed. They attenuate the disturbance and, in steady state, confine it to a screening length of order $\sqrt{D/s}$.

In the pure-diffusion limit $m\to0$, propagation becomes instantaneous but exponentially weak at distance. The telegraph structure of TTE, inherited from the inertia of investment pipelines, is what makes the spillover delay proportional to task-space distance a testable prediction.

# 5. Calibration and Identification

## 5.1 Data

We use the public SCS calibration dataset distributed with the replication package `scs-model` v0.1.0 (Prince, Tabassum and Jahan, 2026): coordinates $(x_i,y_i,z_i)$, observed industry adoption rates (iFactory, 2026; BLF, BRAC University and Solidaridad, 2025), workforce shares (of 4.20 million workers) and female shares (of 2.253 million women) for 12 canonical RMG tasks, together with the published cost parameters, frontier offsets and policy shifts. Table 4 lists the tasks and their SCS automation index $R_i=n\cdot x_i$.

**Table 4. The 12 SCS tasks: coordinates, automation index, observed adoption and TTE-fitted adoption (mid-2026).**

| # | Task | Stage | $x_1$ | $x_2$ | $x_3$ | $R_i$ | Observed adoption | TTE fitted | Female share | Workforce share |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CAD Marker Making | Cutting | 7.2 | 2.2 | 4.4 | −0.098 | 78% | 47% | 18% | 2.5% |
| 2 | Auto Fabric Spreading | Cutting | 8.9 | 2.3 | 2.6 | −0.529 | 58% | 66% | 15% | 3.5% |
| 3 | Computerized Knitting | Knitting | 8.6 | 3.0 | 4.1 | −0.187 | 72% | 51% | 22% | 8.5% |
| 4 | Buttonholing/Bartacking | Sewing | 9.1 | 2.5 | 2.8 | −0.498 | 68% | 65% | 62% | 6.5% |
| 5 | CNC Fabric Cutting | Cutting | 8.4 | 3.2 | 4.3 | −0.100 | 45% | 47% | 14% | 5.5% |
| 6 | RFID Tagging & Packing | Packing | 8.3 | 2.8 | 2.3 | −0.392 | 36% | 60% | 68% | 10.5% |
| 7 | Pocket Welting/Hemming | Sewing | 8.5 | 3.9 | 4.0 | −0.026 | 42% | 43% | 66% | 9.0% |
| 8 | Trimming & Pressing | Finishing | 8.0 | 4.2 | 2.5 | −0.079 | 28% | 46% | 72% | 12.0% |
| 9 | Laser Denim Washing | Washing | 7.6 | 4.4 | 4.8 | +0.282 | 31% | 30% | 25% | 6.0% |
| 10 | AI Vision Quality Check | QC | 7.0 | 6.4 | 5.4 | +0.790 | 14% | 14% | 58% | 8.0% |
| 11 | Multi-Panel 3D Sewing | Sewing | 7.5 | 8.1 | 6.8 | +1.186 | 6% | 7% | 69% | 21.0% |
| 12 | Custom Draping & Repair | Finish/QC | 5.8 | 8.4 | 8.6 | +1.687 | 3% | 3% | 52% | 7.0% |

*Source:* SCS task inventory (Prince, Tabassum and Jahan, 2026, Table 3) and TTE calibration (this paper).

## 5.2 Estimation

We solve the uniform-mode equation for each task from an equilibrium start in 2014 along the historical offset path of Table 3, and fit the model's mid-2026 adoption ($t_{\text{obs}}=2026.45$, the date of the iFactory benchmarks) to observed adoption by nonlinear least squares on the logit scale. Because $\theta^*$ is affine in $x$, the deviation field is spatially uniform along this path. Spillovers ($D$) therefore play no role in the task-level calibration and only matter for localised shocks (Section 6.6).

**Identification.** A single cross-section identifies $s$ (from the dispersion of adoption across $R_i$) and the *effective* offset at which firms behave (from the level). It cannot separate the lag $\tau$ from the horizon $h$, because along the observed path both shift the front in time. We therefore fix $\tau=1$ year, a typical import-and-commissioning lead time for capital equipment, estimate $(s,h)$, and report sensitivity to $\tau$. The damping ratio $\zeta$ and the spillover speed $c$ are not identified from current data. We report the overdamped baseline and treat $\zeta$ and $c$ as scenario parameters.

**Table 5. Calibration results (12 tasks, mid-2026 adoption).**

| Specification | $\tau$ (yr) | $\hat s$ (SE) | $\hat h$ (SE), yr | Logit $R^2$ | RMSE of $A$ | Spearman $\rho$ | AIC |
|---|---|---|---|---|---|---|---|
| **Main: forward-looking, overdamped** | 1.0 | 0.535 (0.084) | 3.65 (1.92) | 0.804 | 0.142 | 0.776 | −7.57 |
| Myopic ($h=0$) | 1.0 | 0.670 (0.108) | 0 (fixed) | 0.732 | 0.165 | 0.776 | −5.81 |
| Sensitivity | 0.5 | 0.535 | 2.61 | 0.804 | 0.142 | 0.776 | −7.57 |
| Sensitivity | 2.0 | 0.535 | 5.85 | 0.804 | 0.142 | 0.776 | −7.57 |
| Damping $\zeta=0.5$ (at main $\hat s,\hat h$) | 1.0 | — | — | 0.804 | 0.142 | 0.776 | — |

*Notes:* AIC $=n\ln(\text{SSE}/n)+2k$ with $n=12$. Spearman $\rho$ is between observed and fitted adoption, with $p=0.003$. Standard errors are from the Jacobian of the least-squares problem. The fit statistics are invariant to $\tau$ because $h$ adjusts to hold the net lead constant.

Three results stand out.

1. **Bounded rationality.** $\hat s=0.535$ log points means a task with a 0.535 log-point cost advantage is automated at a 73% share, not 100%. This is consistent with the dispersion SCS attributes to perception noise.
2. **Forward-looking adoption.** The myopic model is clearly worse (AIC difference 1.76; logit $R^2$ 0.73 against 0.80). In mid-2026 firms behaved as if the frontier offset were $-0.169$, not the myopic $-0.404$: a lead of 0.235 log points, or 3.2 years of projected cost drift. The estimated horizon $\hat h=3.65$ years, about half the seven-year amortisation life used by SCS, means firms had substantially priced in the December 2026 wage revision before it took effect. Across $\tau\in[0.5,2]$, the implied net lead $h/2-\tau$ in the drift regime is stable at 0.8–0.9 years.
3. **Fit.** TTE reproduces the SCS ordering (Spearman 0.78, identical to the SCS adoption-rate validation). The largest residuals are where SCS also noted idiosyncrasies: CAD marker making and computerised knitting (structured digital tasks adopted faster than costs alone predict) and RFID packing and trimming (adopted more slowly, consistent with low Grade-4 wages reducing urgency).

![Figure 1. Observed versus TTE-fitted automation adoption for the 12 SCS tasks (mid-2026), main forward-looking specification.](out/fig_tte1_fit.png){width=6.3in}

# 6. Dynamic Results for the Bangladesh RMG Sector

## 6.1 Adoption paths and crossing years

Figure 2 shows the fitted adoption paths from 2014 to 2041. Each statutory wage revision produces a kink in adoption, which appears *before* the effective date because of the planning horizon. Table 6 reports projected adoption and the year in which each task crosses majority automation ($A=\tfrac12$).

![Figure 2. TTE automation share $A_i(t)$ for the 12 SCS tasks, 2014–2041, medium factories. Dashed vertical lines mark the effective dates of minimum-wage revisions; the dotted line marks the observation date (mid-2026).](out/fig_tte2_paths.png){width=6.3in}

**Table 6. Projected automation share and majority-automation crossing year, medium factories (baseline).**

| Task | $R_i$ | 2026 (fit) | 2028 | 2031 | 2036 | 2041 | Crosses $A=\tfrac12$ |
|---|---|---|---|---|---|---|---|
| Auto Fabric Spreading | −0.529 | 0.66 | 0.74 | 0.82 | 0.90 | 0.95 | before 2026 |
| Buttonholing/Bartacking | −0.498 | 0.65 | 0.73 | 0.81 | 0.89 | 0.94 | before 2026 |
| RFID Tagging & Packing | −0.392 | 0.60 | 0.68 | 0.77 | 0.87 | 0.93 | before 2026 |
| Computerized Knitting | −0.187 | 0.51 | 0.60 | 0.70 | 0.82 | 0.90 | mid-2026 |
| CNC Fabric Cutting | −0.100 | 0.47 | 0.56 | 0.67 | 0.80 | 0.89 | 2026.9 |
| CAD Marker Making | −0.098 | 0.47 | 0.56 | 0.66 | 0.80 | 0.89 | 2027.0 |
| Trimming & Pressing | −0.079 | 0.46 | 0.55 | 0.66 | 0.79 | 0.88 | 2027.1 |
| Pocket Welting/Hemming | −0.026 | 0.43 | 0.52 | 0.63 | 0.78 | 0.87 | 2027.5 |
| Laser Denim Washing | +0.282 | 0.30 | 0.38 | 0.49 | 0.66 | 0.80 | 2031.2 |
| AI Vision Quality Check | +0.790 | 0.14 | 0.19 | 0.27 | 0.43 | 0.60 | 2038.1 |
| Multi-Panel 3D Sewing | +1.186 | 0.07 | 0.10 | 0.15 | 0.26 | 0.42 | ≈2043 |
| Custom Draping & Repair | +1.687 | 0.03 | 0.04 | 0.07 | 0.12 | 0.22 | ≈2050 |

*Notes:* Crossing years after 2041 are from the closed form (14) with $\ell=\hat h/2-\tau=0.83$ years. For tasks crossing in the drift regime, (14) and the numerical solution agree to 0.01 years.

The crossing sequence follows $R_i$ exactly, as Theorem 3 requires. In the drift regime, consecutive crossings are separated by $(R_j-R_i)/g$. Laser washing and AI vision QC are about 6.9 years apart because their indices differ by 0.508. The two female-dominated tasks that SCS places immediately next to the 2026 frontier, trimming and pressing (72% female) and pocket welting and hemming (66% female), cross majority automation in 2027. SCS's static analysis placed their crossing within the 2026–2031 window, and TTE dates it precisely.

## 6.2 The moving frontier

Figure 3 shows the frontier in the complexity–skill plane at intensity $x_1=8$. The realised TTE front ($A=\tfrac12$) tracks the static SCS line. It is slightly behind it at the December 2026 step, because adjustment takes time after a jump, and then ahead of it during the drift regime by $\ell\,g=0.06$ log points, because firms look ahead. The front advances through task space at 0.29 task units per year along $n/\lVert n\rVert$. At that speed it takes about 3.4 years to advance one task unit.

![Figure 3. Static SCS frontier $R=\psi(t)$ (solid) and realised TTE front $A=\tfrac12$ (dashed) in the complexity–skill plane at intensity $x_1=8$, for December 2026, 2031 and 2036. Task markers are placed at their own $(x_2,x_3)$ coordinates; marker area is proportional to workforce share.](out/fig_tte7_frontier.png){width=6.3in}

## 6.3 Labour displacement and gender exposure

TTE converts adoption into displacement. Holding output constant, the manual task volume of task $i$ automated after the observation date is $\Delta W_i(t)=W_i\,[A_i(t)-A_i(t_{\text{obs}})]/[1-A_i(t_{\text{obs}})]$, and its female component is $f_i\,\Delta W_i$. Table 7 compares this with the SCS static *exposure* (all workers in tasks below the frontier).

**Table 7. Projected displacement (millions of workers, constant output), medium-factory baseline.**

| Year | TTE displaced, total | TTE displaced, women | Women as share of displaced | Myopic TTE, total | SCS static exposure, total (women) |
|---|---|---|---|---|---|
| 2028 | 0.52 | 0.26 | 50.4% | 0.49 | 2.44 (1.23) |
| 2031 | 1.16 | 0.59 | 50.5% | 1.08 | 2.44 (1.23) |
| 2036 | 2.02 | 1.03 | 51.0% | 1.78 | 2.69 (1.30) |
| 2041 | 2.70 | 1.40 | 51.7% | 2.40 | 3.02 (1.49) |

![Figure 4. TTE dynamic displacement (solid; manual task volume automated after mid-2026) against SCS static exposure (dashed steps; all workers in tasks below the frontier), total and female, 2026–2041.](out/fig_tte3_displacement.png){width=6.3in}

The two measures answer different questions. SCS exposure counts every worker in a task once the task is cost-justified, so it jumps by 1.13 million at the December 2026 wage revision. TTE displacement measures how much of that work is actually automated, and when. By 2031, the year by which SCS projects 2.44 million workers exposed, TTE projects that 1.16 million workers' worth of manual task volume will actually have been automated. That is 48% of the exposure, because even cost-justified tasks are automated gradually and incompletely (bounded rationality, $\hat s=0.535$).

Women account for just over half of projected displacement throughout, slightly below their 53.6% share of the workforce. Early waves hit male-dominated cutting and knitting tasks. Later waves increasingly reach female-dominated finishing, packing and sewing. By 2041, cumulative female displacement reaches 1.40 million, 61.9% of the 2.253 million women in the sector. This figure is independently close to the Centre for Policy Dialogue's (CPD, 2026) warning that up to 60% of female RMG employment could face displacement pressure by 2041. TTE's total of 2.70 million by 2041 is higher than CPD's net job-loss estimate of 1.22 million. This is expected, because TTE measures gross automated task volume at constant output and abstracts from output growth and from the reinstatement of new labour-intensive tasks (Acemoglu and Restrepo, 2019). It is an upper envelope for gross displacement, not a forecast of net employment.

## 6.4 Economic health: a J-curve

The sector economic-health index $\mathcal H(t)=\sum_i w_i\,A_i(1-e^{-\Delta_i})$ measures the realised unit-cost saving from automation as a share of manual cost. It is $-0.18$ in mid-2026, $-0.02$ in 2028, $+0.05$ in 2031, $+0.20$ in 2036 and $+0.35$ in 2041, crossing zero around 2029. Health is negative at first because forward-looking firms automate tasks whose costs are not yet below manual costs at current prices. They pay a transitional cost premium in exchange for being positioned when wages rise. This is a task-level analogue of the productivity J-curve that accompanies general-purpose technologies (Brynjolfsson, Rock and Syverson, 2021). It warns that early automation can depress measured cost-efficiency before it improves it.

## 6.5 Factory size and policy scenarios

**Table 8. Majority-automation crossing year by stratum and policy (medium baseline unless stated), and displacement in 2031 and 2041.**

| Task | Medium | Small | Large | Duty/TTI exemption (+0.1075) | Grid/BESS (+0.0248) | Automation surcharge (−0.0593) |
|---|---|---|---|---|---|---|
| CNC Fabric Cutting | 2026.9 | 2029.3 | before 2026 | 2026.5 | 2026.8 | 2027.3 |
| Trimming & Pressing | 2027.1 | 2029.6 | before 2026 | 2026.6 | 2027.0 | 2027.5 |
| Pocket Welting/Hemming | 2027.5 | 2030.3 | before 2026 | 2026.9 | 2027.4 | 2028.1 |
| Laser Denim Washing | 2031.2 | 2034.4 | 2028.6 | 2029.8 | 2030.9 | 2032.0 |
| AI Vision Quality Check | 2038.1 | after 2041 | 2035.3 | 2036.6 | 2037.7 | 2038.9 |
| Multi-Panel 3D Sewing | after 2041 | after 2041 | 2040.7 | after 2041 | after 2041 | after 2041 |
| Displaced 2031, total (women), M | 1.16 (0.59) | 0.98 (0.49) | 1.32 (0.67) | 1.32 (0.67) | 1.20 (0.61) | 1.08 (0.54) |
| Displaced 2041, total (women), M | 2.70 (1.40) | 2.46 (1.26) | 2.89 (1.51) | 2.83 (1.47) | 2.73 (1.41) | 2.63 (1.35) |

*Notes:* Policy shifts in $\psi$ are the SCS Table 9 values, applied from 2027. Through the planning horizon, firms respond to them in advance.

In the drift regime, any permanent shift $\delta\psi$ moves every crossing by $\delta\psi/g$ years. Large factories automate about 2.6–2.8 years ahead of medium ones and small factories about 3.2 years behind. Full duty and TTI exemption on automation equipment and spare parts brings crossings forward by about 1.4 years and adds 0.16 million to 2031 displacement (0.08 million women). A targeted surcharge on finishing automation delays crossings by about 0.8 years. TTE therefore converts the SCS policy levers into *time bought* for reskilling. The surcharge buys about nine to ten months for the 0.61 million women in trimming, pressing and pocket welting.

## 6.6 Overshooting and spillover waves

The overdamped baseline is the best-fitting specification, but $\zeta$ is not identified. Figure 5 shows the response of a task at the frontier to the December 2026 wage step under alternative damping. With $\zeta=0.5$, adoption overshoots its new equilibrium by 15% (16% in log-odds, as Theorem 5 predicts: $e^{-\pi\cdot0.5/\sqrt{0.75}}=0.163$), peaking 3.6 years after the shock before settling. With $\zeta\ge1$ there is no overshoot, and adoption settles to within 2% in 2.9–3.9 years.

![Figure 5. Response of the automation share of a frontier task to the December 2026 minimum-wage step ($\Delta\psi=+0.3075$) for damping ratios $\zeta\in\{0.5,1,2,\infty\}$, with $\tau=1$ year and $\hat s=0.535$.](out/fig_tte4_step.png){width=6.3in}

Figures 6 and 7 illustrate Theorem 6 with a localised technology shock: an AI-vision breakthrough that raises the cost-justified log-odds by one unit around the AI vision QC task ($x_2=6.4$, $x_3=5.4$; Gaussian width 1.0). The simulation uses $\hat s$, $\tau=1$, $\zeta=0.7$ and an illustrative spillover speed $c=1$ task unit per year. The disturbance spreads outwards and is attenuated with distance (screening length $\sqrt{D/s}=0.71$). Neighbouring tasks respond in the order of their task-space distance. Laser denim washing (distance 2.1) reaches half its steady response after 1.1 years, multi-panel 3D sewing (2.2) after 1.2 years, pocket welting (2.9) after 1.6 years, and the cutting tasks (3.4–5.0) after 2.0–3.2 years. The leading edge of the disturbance advances at 0.84 task units per year, below the theoretical bound $c=1$, as finite-speed propagation requires.

![Figure 6. Spillover wave from a localised technology shock centred on AI vision QC (star) in the complexity–skill plane, at $t=0.5$, 1, 2 and 4 years.](out/fig_tte5_wave.png){width=6.3in}

![Figure 7. Arrival-time map of the spillover wave with the 12 SCS tasks projected onto the complexity–skill plane.](out/fig_tte6_arrival.png){width=6.3in}

# 7. Falsifiable Predictions

TTE makes the following predictions, each testable with factory panels or administrative data.

- **P1 (ordering).** Tasks reach majority automation in increasing order of $R_i=n\cdot x_i$, with spacing $(R_j-R_i)/g$ in years. The current cross-section agrees (Spearman 0.78), and the remaining test is timing.
- **P2 (anticipation).** Adoption rises *before* the effective date of announced wage revisions. With $\hat h\approx3.7$ years, the response to the December 2026 revision should be largely complete within about a year of it taking effect. A myopic economy would instead show adoption starting only after the effective date. Machine import records (NBR customs data) around announcement and effective dates discriminate between the two.
- **P3 (gradient).** $\partial t^*/\partial x_j=n_j/g$: about 2.4 years of delay per unit of complexity, 1.6 per unit of skill, and 1.9 years of advance per unit of intensity.
- **P4 (overshooting).** Factories or subsectors with long installation pipelines relative to adjustment friction ($\mu^2<4ms$) should over-automate after cost shocks and then partly reverse (idle or resold machines). Those with high friction should converge monotonically.
- **P5 (spillover delay).** After a task-specific technology shock, adoption in neighbouring tasks rises with a delay at least proportional to task-space distance divided by $c=\sqrt{D/m}$, with amplitude decaying over a screening length $\sqrt{D/s}$. Staggered roll-outs of a technology across factories identify $c$ and $D$.
- **P6 (stratum and gender).** Large factories run about 2.6–2.8 years ahead of medium ones and small factories about 3.2 years behind. Women make up roughly half of displacement, with their share rising as the front enters finishing, packing and sewing.

# 8. Discussion

## 8.1 Policy implications

TTE adds three things to the SCS policy analysis. First, it dates the risk. The two female-dominated finishing and sewing tasks next to the frontier cross majority automation in 2027, not at some point before 2031. Reskilling programmes for the roughly 0.61 million women in these tasks are therefore urgent rather than medium-term. Second, it shows that announcements matter. Because firms are forward-looking, the labour-market effects of a wage revision or a duty change begin when it becomes credible, not when it takes effect, and reskilling budgets should be released at announcement. Third, it turns cost levers into time. Every 0.074 log points of frontier shift is one year of adoption timing. An annual "frontier monitor" built from public EPB, BERC, NBR and Minimum Wage Board data, as SCS proposes, can now report years of lead time, not only the position of the frontier.

## 8.2 Limitations

1. **Identification.** One cross-section of 12 tasks identifies $s$ and the effective offset, not $\tau$, $h$, $\zeta$ or $D$ separately. The horizon estimate is imprecise (SE 1.9 years), and the overshooting and spillover results are illustrative. Panel data on adoption by task and year would identify the dynamics.
2. **Inherited data limitations.** TTE inherits the SCS calibration: secondary-data task coordinates, a reconstructed 36-cell panel, and linear cost drift after 2026 (Prince, Tabassum and Jahan, 2026).
3. **Constant output and no new tasks.** Displacement is computed at constant output. Demand growth and the creation of new tasks (machine maintenance, data-driven quality assurance) would offset part of it. Reinstatement could be added as a source term for the labour field.
4. **Exogenous costs.** $\psi(t)$ is exogenous. Large-scale automation could feed back on wages and machine prices.
5. **Perfect foresight within the horizon.** The planning horizon assumes firms correctly anticipate the cost path. Expectations formed adaptively, or uncertainty with option values (Dixit and Pindyck, 1994), would modify the lead.

## 8.3 Extensions

The field formulation suggests natural extensions. (i) *Labour mobility*: an explicit continuity equation for workers moving through task space by retraining, with displaced workers diffusing towards higher-complexity tasks, would model reinstatement. (ii) *Stochastic TTE*: adding noise to (7) (a Langevin equation) would produce distributions of crossing times and risk-adjusted policy analysis. (iii) *Multi-sector TTE*: coupling sectoral fields through shared labour and capital markets would model whether workers displaced from RMG move to other sectors. (iv) *Task-space geometry*: replacing the Euclidean spillover term with an anisotropic metric $D_{ij}\,\partial_i\varphi\,\partial_j\varphi$ would allow technology to diffuse more easily along some task dimensions than others, which is estimable from staggered roll-outs. (v) *Forward-looking dynamics*: deriving the target from a discounted optimal-control problem with quadratic adjustment costs would replace the planning-horizon assumption with a saddle-path solution.

# 9. Conclusion

This paper developed the Task-Technology Equilibrium model as the dynamic generalisation of the Static Cost Substitution model of Prince, Tabassum and Jahan (2026). Treating the automation share of every production task as a field over task space, and deriving its evolution from a Principle of Least Economic Action with Rayleigh dissipation, yields a damped Klein–Gordon equation whose stationary state is the SCS adoption rule, whose energy dissipates, whose realised front is the SCS hyperplane shifted by a closed-form lead or lag, and whose disturbances travel across task space at a finite speed. These are proved results, not analogies.

Calibrated to Bangladesh's garment industry, TTE finds forward-looking adoption that runs about 3.2 years of cost drift ahead of the myopic frontier. It dates the crossing of female-dominated finishing and sewing tasks to 2027, laser washing to 2031 and AI vision quality control to 2038, while complex sewing and custom draping remain majority-manual beyond 2041. It projects 1.16 million workers' worth of automated manual work by 2031 and 2.70 million by 2041 at constant output, with women about half of the total and, by 2041, 62% of women in the sector affected. The sector's cost-efficiency follows a J-curve before automation pays off. The framework makes six falsifiable predictions and identifies the panel data needed to estimate the parameters that a single cross-section cannot. The broader aim is to make the economics of automation dynamic by treating technological change as a process that moves through the structured space of human productive tasks, with speeds, lags and spillovers that can be measured, rather than as a one-off shock to a static allocation.

# Acknowledgements

The author thanks the co-authors of the SCS study, Sadia Tabassum and Mirza Khursed Jahan, and the HSTU Research Society for discussion and encouragement.

# Data and Code Availability

All inputs are from the public SCS replication package `scs-model` v0.1.0 and the sources it documents. The TTE simulation code (`tte_sim.py`) reproduces every table and figure in this paper and is available from the author.

# Conflicts of Interest

The author declares no conflicts of interest.

# References

Abel, A. B., & Eberly, J. C. (1994). A unified model of investment under uncertainty. *American Economic Review, 84*(5), 1369–1384. https://doi.org/10.2307/2117777

Acemoglu, D., & Autor, D. (2011). Skills, tasks and technologies: Implications for employment and earnings. In O. Ashenfelter & D. Card (Eds.), *Handbook of Labor Economics* (Vol. 4B, pp. 1043–1171). Elsevier. https://doi.org/10.1016/S0169-7218(11)02410-5

Acemoglu, D., & Restrepo, P. (2018). The race between man and machine: Implications of technology for growth, factor shares, and employment. *American Economic Review, 108*(6), 1488–1542. https://doi.org/10.1257/aer.20160696

Acemoglu, D., & Restrepo, P. (2019). Automation and new tasks: How technology displaces and reinstates labor. *Journal of Economic Perspectives, 33*(2), 3–30. https://doi.org/10.1257/jep.33.2.3

Acemoglu, D., & Restrepo, P. (2020). Robots and jobs: Evidence from US labor markets. *Journal of Political Economy, 128*(6), 2188–2244. https://doi.org/10.1086/705716

Amemiya, T. (1981). Qualitative response models: A survey. *Journal of Economic Literature, 19*(4), 1483–1536.

Anderson, S. P., de Palma, A., & Thisse, J.-F. (1992). *Discrete Choice Theory of Product Differentiation*. MIT Press.

Autor, D. H., & Dorn, D. (2013). The growth of low-skill service jobs and the polarization of the US labor market. *American Economic Review, 103*(5), 1553–1597.

Autor, D. H., Levy, F., & Murnane, R. J. (2003). The skill content of recent technological change: An empirical exploration. *Quarterly Journal of Economics, 118*(4), 1279–1333.

Bangladesh Labour Foundation, BRAC University, & Solidaridad Network Asia. (2025). *Assessment of Technological Transition in the Apparel Sector of Bangladesh and Its Impact on the Workers*. https://blfbd.com/assessment-of-technological-transition-in-apparel-sector-of-bangladesh-and-its-impact-on-the-workers/

Bass, F. M. (1969). A new product growth for model consumer durables. *Management Science, 15*(5), 215–227.

BRAC University, Ethical Trading Initiative Bangladesh, & GIZ. (2023). *Where Are the Women? A Study on the Declining Number of Women Workers in the Bangladesh RMG Industry*. https://www.ethicaltrade.org/resources/guidance-and-reports/where-are-women

Brynjolfsson, E., Rock, D., & Syverson, C. (2021). The productivity J-curve: How intangibles complement general purpose technologies. *American Economic Journal: Macroeconomics, 13*(1), 333–372.

Centre for Policy Dialogue (CPD). (2026). *Is Bangladesh Ready for the Future of Work? Preparing the Labour Market for Automation, AI, and Structural Transition*. Dhaka: CPD.

Comin, D., & Hobijn, B. (2010). An exploration of technology diffusion. *American Economic Review, 100*(5), 2031–2059.

Courant, R., & Hilbert, D. (1962). *Methods of Mathematical Physics, Vol. II: Partial Differential Equations*. Interscience.

Dixit, A. K., & Pindyck, R. S. (1994). *Investment under Uncertainty*. Princeton University Press.

Evans, L. C. (2010). *Partial Differential Equations* (2nd ed.). American Mathematical Society.

Farmer, J. D., & Foley, D. (2009). The economy needs agent-based modelling. *Nature, 460*, 685–686.

Geroski, P. A. (2000). Models of technology diffusion. *Research Policy, 29*(4–5), 603–625.

Goldstein, H., Poole, C., & Safko, J. (2002). *Classical Mechanics* (3rd ed.). Addison-Wesley.

Goos, M., Manning, A., & Salomons, A. (2014). Explaining job polarization: Routine-biased technological change and offshoring. *American Economic Review, 104*(8), 2509–2526.

Gould, J. P. (1968). Adjustment costs in the theory of investment of the firm. *Review of Economic Studies, 35*(1), 47–55. https://doi.org/10.2307/2974406

Griliches, Z. (1957). Hybrid corn: An exploration in the economics of technological change. *Econometrica, 25*(4), 501–522.

Hall, R. E. (2004). Measuring factor adjustment costs. *Quarterly Journal of Economics, 119*(3), 899–927.

Hamermesh, D. S., & Pfann, G. A. (1996). Adjustment costs in factor demand. *Journal of Economic Literature, 34*(3), 1264–1292.

iFactory. (2026). *Bangladesh RMG Industry Digital Transformation Roadmap: Adoption Rates & Capex Benchmarks*. https://ifactoryapp.com/industries/textile-manufacturing/bangladesh-rmg-industry-digital-transformation

Kleinert, H. (2009). *Path Integrals in Quantum Mechanics, Statistics, Polymer Physics, and Financial Markets* (5th ed.). World Scientific.

Lucas, R. E. (1967). Adjustment costs and the theory of supply. *Journal of Political Economy, 75*(4), 321–334.

Mansfield, E. (1961). Technical change and the rate of imitation. *Econometrica, 29*(4), 741–766.

Mantegna, R. N., & Stanley, H. E. (1995). Scaling behaviour in the dynamics of an economic index. *Nature, 376*, 46–49.

Mantegna, R. N., & Stanley, H. E. (2000). *An Introduction to Econophysics: Correlations and Complexity in Finance*. Cambridge University Press.

Mattsson, L.-G., & Weibull, J. W. (2002). Probabilistic choice and procedurally bounded rationality. *Games and Economic Behavior, 41*(1), 61–78. https://doi.org/10.1016/S0899-8256(02)00014-3

McFadden, D. (1974). Conditional logit analysis of qualitative choice behavior. In P. Zarembka (Ed.), *Frontiers in Econometrics* (pp. 105–142). Academic Press.

Pazy, A. (1983). *Semigroups of Linear Operators and Applications to Partial Differential Equations*. Springer.

Prince, G. K. K., Tabassum, S., & Jahan, M. K. (2026). *Mapping the Automation Frontier: A Task-Level Cost-Substitution Framework for Bangladesh's Ready-Made Garment Industry* (January 1, 2026). SSRN Working Paper No. 7765579. https://ssrn.com/abstract=7765579 or http://dx.doi.org/10.2139/ssrn.7765579

Prince, G. K. K., Tabassum, S., & Jahan, M. K. (2026). *scs-model: Replication Package for Mapping the Automation Frontier in Bangladesh's RMG Industry* (Version 0.1.0) [Computer software].

# Appendix A. Proofs and Derivations

**A.1 Euler–Lagrange–Rayleigh equation.** For a variation $\theta\to\theta+\varepsilon\eta$ with $\eta(\cdot,0)=\eta(\cdot,T)=0$ (and $\theta^*$ prescribed), $\delta S=\int_0^T\!\int_\Omega\big[m\theta_t\eta_t-D\nabla\varphi\cdot\nabla\eta-s\varphi\eta\big]\,dx\,dt$. Integrating by parts in $t$ and $x$, $\delta S=\int_0^T\!\int_\Omega\big[-m\theta_{tt}+D\nabla^2\varphi-s\varphi\big]\eta\,dx\,dt-\int_0^T\!\int_{\partial\Omega}D\,\partial_\nu\varphi\,\eta\,dS\,dt$. Requiring $\delta S=\int\!\int(\partial\mathcal R/\partial\theta_t)\,\eta=\int\!\int\mu\theta_t\eta$ for all $\eta$ gives (6) in the interior and the natural boundary condition $\partial_\nu\varphi=0$. Because dissipation acts on the absolute rate $\theta_t=\varphi_t+\theta^*_t$, a moving target generates the forcing $-\mu\theta^*_t$ in (7). If dissipation acted on $\varphi_t$ instead, the forcing would vanish and the lag $\tau$ in Theorem 3 would be zero. The data's rejection of the myopic model does not depend on this choice, because $h$ and $\tau$ enter only through their net effect.

**A.2 Energy identity.** With frozen costs, multiplying (7) by $\varphi_t$ and integrating gives $\frac{d}{dt}\int\big[\tfrac m2\varphi_t^2+\tfrac s2\varphi^2\big]dx+\int D\nabla\varphi\cdot\nabla\varphi_t\,dx=-\mu\int\varphi_t^2\,dx$. The second term equals $\frac{d}{dt}\int\tfrac D2\lvert\nabla\varphi\rvert^2dx$ after integration by parts, because the boundary term vanishes under $\partial_\nu\varphi=0$.

**A.3 Modal decay rate.** For $m\lambda^2+\mu\lambda+q=0$ with $q=s+D\kappa\ge s>0$: if $\mu^2\ge4mq$, both roots are real and negative, and the slower one is $\lambda_+=(-\mu+\sqrt{\mu^2-4mq})/(2m)\le(-\mu+\sqrt{\mu^2-4ms})/(2m)<0$. If $\mu^2<4mq$, $\operatorname{Re}\lambda=-\mu/(2m)$. Hence $\gamma=\min\{\mu/(2m),\,(\mu-\sqrt{\max(\mu^2-4ms,0)})/(2m)\}>0$ uniformly in $k$. In the overdamped limit $m\to0$, $\gamma\to s/\mu=1/\tau$.

**A.4 Crossing times in the drift regime.** With $\psi(t)=-0.0969+0.074\,(t-2026.92)$, $\hat h=3.65$ and $\tau=1$, (14) gives $t^*_i=2026.92+(R_i+0.0969)/0.074-0.83$. For example, laser washing ($R=0.282$) gives $2031.2$ and AI vision QC ($R=0.790$) gives $2038.1$, matching the numerical solution.

# Appendix B. Numerical Methods and Reproducibility

The uniform-mode equation for each task was integrated with `scipy.integrate.solve_ivp` (LSODA, maximum step 0.01 years). Integration was split at every discontinuity of $\psi$ and every kink of $\psi_h$, and the planning-horizon average $\psi_h$ was computed analytically from the piecewise path (verified against adaptive quadrature to $6\times10^{-12}$). Calibration used `scipy.optimize.least_squares` on logit residuals with bounds $s\in[0.05,5]$ and $h\in[0,7]$. The two-dimensional spillover simulation solved (7) on a $101\times101$ grid over $(x_2,x_3)\in[0,10]^2$ at $x_1=8$ with mirror-ghost Neumann boundaries and an explicit damped leapfrog scheme ($\Delta x=0.1$, $\Delta t=0.025$ years, within the CFL limit). All computations are in `tte_sim.py`. All headline numbers were re-computed independently: the static logit regression of $\operatorname{logit}(A_{\text{obs}})$ on $R_i$ reproduces $\hat s=0.5346$, the effective offset $-0.169$ and $R^2=0.804$ exactly, and the closed-form crossing times match the numerical ones.

# Appendix C. Why the Conservative Bilinear Formulation Was Abandoned

An earlier draft of this paper specified four independent fields $(H,L,A,K)$ with Lagrangian $\mathcal L=\tfrac12(H_t^2+L_t^2+A_t^2+K_t^2)-\tfrac{c_H}{2}\lvert\nabla H\rvert^2-V$ and potential $V=\omega L+rK+c_AA-\alpha HA-\beta HK+\gamma HL$. Its Euler–Lagrange equations are correct, but the model has four defects that the present formulation removes.

1. **Inconsistent equilibrium.** Stationarity requires simultaneously $H=-\omega/\gamma$, $H=c_A/\alpha$ and $H=r/\beta$ (and $\alpha A+\beta K=\gamma L$). These are compatibility conditions on parameters, not three alternative equilibrium levels. For generic parameters no static equilibrium exists.
2. **No minimum.** $V$ is linear in $L$, $A$ and $K$, and therefore unbounded below. Its Hessian in $(H,L,A,K)$ has zero diagonal and nonzero off-diagonal entries, so it is indefinite: any stationary point is a saddle.
3. **Instability.** Linearising and substituting $e^{i\Omega t}$ gives $\Omega^4=\alpha^2+\beta^2+\gamma^2$ (the draft reported $\alpha^2+\beta^2-\gamma^2$ because of a sign error). This quartic always has a pair of imaginary roots in $\Omega$, so there is always an exponentially growing mode. No parameter condition makes the system stable.
4. **No convergence or cost minimisation.** Hamilton's principle without dissipation makes the action stationary, not minimal, and conserves energy, so trajectories do not settle at a cost-minimising configuration.

The TTE model of Section 3 keeps the draft's central ideas (task space as a manifold, four economically interpreted fields, a least-action principle, wave-like propagation and calibration to the RMG sector) and replaces the bilinear conservative system with a convex potential derived from SCS and a Rayleigh dissipation function. The result is a model that is well posed, convergent and testable.
