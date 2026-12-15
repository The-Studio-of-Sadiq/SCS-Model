---
title: "The Task-Technology Equilibrium (TTE) Model: A Dissipative Field Framework for Automation Dynamics over Task Space, with a First Calibration to Bangladesh's Ready-Made Garment Industry"
---

**Golam Kuadir Khan Prince**

Department of Electrical and Electronic Engineering, Hajee Mohammad Danesh Science and Technology University, Dinajpur-5200, Bangladesh

Corresponding author: golamkuadirkhanprince@gmail.com

Working paper, version 3, December 2026

# Abstract

Task-based theories of automation explain *which* tasks machines take over, but they say little about *when* this happens or *how fast*. This paper develops the Task-Technology Equilibrium (TTE) model, a dynamic framework for any sector whose task-level automation and labour costs can be written as log-linear functions of task attributes. TTE generalises the Static Cost Substitution (SCS) model of Prince, Tabassum and Jahan (2026), which derives a static automation frontier as a hyperplane in a task space of intensity, complexity and skill.

TTE treats the automation share of each task as a single primary field over task space, with labour, capital and an economic-health index as derived fields. Its dynamics follow from a Principle of Least Economic Action with dissipation. The potential is the bounded-rationality free energy of the cost comparison. The inertia and friction terms use the natural (Fisher–Shahshahani) metric on shares. Spillovers between neighbouring tasks add a gradient term.

We show that the resulting free-energy dynamics reduce *exactly* to a linear relaxation of the log-odds of automation when inertia is negligible. This yields the logistic diffusion law, with a target set by costs. With inertia, the dynamics equal a damped linear Klein–Gordon equation plus a quadratic velocity correction, which is negligible numerically (at most 0.005 in adoption share).

We prove six results:

1. The stationary state is the logit form of the SCS rule, and it collapses to the SCS hyperplane as noise vanishes.
2. The dynamics dissipate energy, converge globally in the overdamped case, and are locally exponentially stable with inertia.
3. Under trending costs, the realised adoption front is the SCS hyperplane shifted in time by a closed-form lead or lag.
4. Automation timing rises with complexity and skill and falls with intensity.
5. Adjustment overshoots locally if and only if $\mu^2<4ms$.
6. Localised shocks propagate at the finite speed $c=(D/m)^{1/2}$, with screening length $(D/s)^{1/2}$.

As a first calibration, we fit TTE to the 12-task SCS dataset for Bangladesh's ready-made garment (RMG) industry. In mid-2026, adoption sits ahead of the myopic cost frontier in 96% of bootstrap draws. This is consistent with, but does not prove, firms anticipating the December 2026 minimum-wage revision. In the cross-section, TTE fits as well as a static logit and slightly worse than a conventional diffusion benchmark. Its added value lies in theory-consistent structure and in dynamic projection.

Under the baseline path and at constant output, the gross manual task volume automated after mid-2026 is 1.16 million worker-equivalents by 2031 (95% bootstrap interval 0.97–1.32) and 2.70 million by 2041 (2.32–2.96). These are not forecasts of job losses: they ignore output growth and new-task creation. We state falsifiable predictions and identify the parameters that current data cannot pin down.

**Keywords:** task-based automation; automation frontier; field theory; least action; Rayleigh dissipation; Fisher metric; technology diffusion; adjustment costs; bounded rationality; labour displacement; ready-made garments; Bangladesh

**JEL codes:** J23, J24, O33, O14, C61, L67

# 1. Introduction

How technological change redistributes work across tasks is one of the central questions of contemporary economics. Two frameworks dominate. The routine-biased technical change literature (Autor, Levy and Murnane, 2003; Autor and Dorn, 2013; Goos, Manning and Salomons, 2014) and the task-based model of Acemoglu and Restrepo (2018, 2019) both explain which tasks are exposed to automation by comparing, task by task, the costs or comparative advantages of machines and workers. Both are essentially static. They locate the boundary between automated and manual tasks at a point in time. They do not describe the path the economy takes when that boundary moves, how quickly adoption responds to a change in costs, or how a breakthrough in one task affects neighbouring tasks.

The Static Cost Substitution (SCS) model (Prince, Tabassum and Jahan, 2026) applies the task-based logic to a developing-country manufacturing sector, Bangladesh's ready-made garment (RMG) industry:

- It places each production task at a point of a task space $\Omega=[0,10]^3$ (intensity, complexity, skill).
- It specifies exponential task-level cost schedules that include developing-country frictions: import duties, captive diesel backup, infrastructure upgrades and training.
- It shows that the automation frontier is a hyperplane, whose normal vector and time-varying offset follow from the estimated cost parameters.

SCS is explicitly static, and its authors reserve dynamics for a companion framework. This paper develops that framework.

The Task-Technology Equilibrium (TTE) model describes an economy as a field rather than as independent static problems: a continuously evolving distribution of automation over the space of tasks. We write an action functional over task space and time, derive the governing equations by the calculus of variations, and state precisely which results are exact, which are local, and which are approximations. The theory is general. It applies to any sector in which task-level automation and labour costs are log-linear in task attributes. Bangladesh's RMG sector is its first calibration, not the limit of its applicability.

**Contribution.** None of TTE's mathematical ingredients is new on its own. The novelty lies in combining them:

- Task-space representations of automation exist (Acemoglu and Restrepo, 2018; Hodge, 2025).
- Dynamic task-based models with frictions exist (Charalampidis, 2024).
- Diffusion equations over geographic or cost space exist (Comin, Dmitriev and Rossi-Hansberg, 2012; Knez, 2023).
- Logistic diffusion and convex adjustment costs are classic.

TTE integrates six elements:

1. A cost frontier derived from SCS.
2. A bounded-rationality (free-energy) adoption equilibrium.
3. Second-order dissipative dynamics, written in the natural metric for shares.
4. A spillover mechanism over task space with finite propagation speed.
5. Closed-form timing of the adoption front.
6. Calibration to a developing-country manufacturing sector.

**Results.** Using the Fisher–Shahshahani metric for inertia and friction makes the free-energy dynamics reduce exactly to a linear log-odds relaxation in the overdamped limit (Proposition 1). The calibrated model is therefore the exact free-energy model, not an approximation of it. With inertia, the dynamics are the linear-quadratic model plus a velocity-squared correction. We bound that correction both analytically and numerically. Six theorems follow, covering static limit, stability, frontier timing, heterogeneity, overshooting and propagation.

The calibration delivers one empirical regularity and one negative result. The regularity is that, in mid-2026, adoption across tasks sits ahead of the myopic SCS frontier. The effective frontier offset is $-0.17$ rather than $-0.40$, and it lies above the myopic value in 96% of bootstrap draws. A planning horizon in the potential captures this, which is consistent with forward-looking investors anticipating the December 2026 wage revision. Other explanations remain possible, among them financing, procurement cycles and buyer mandates. The negative result is that a single cross-section cannot show TTE to be superior to simpler models: it fits exactly as well as a static logit and slightly worse than a conventional diffusion benchmark. We report both results.

**Outline.** Section 2 positions TTE in the literature. Section 3 develops the model in general form. Section 4 states and proves the main results. Section 5 presents calibration, identification and robustness. Section 6 reports dynamic results for the Bangladesh RMG sector, Section 7 lists falsifiable predictions, Section 8 discusses policy, limitations and extensions, and Section 9 concludes. Appendix A collects proofs, Appendix B describes the numerical methods, and Appendix C explains why an earlier conservative four-field formulation was abandoned.

# 2. Related Literature and Positioning

**Task-based models and polarisation.** Autor, Levy and Murnane (2003) classify tasks by routine content and show that computerisation substitutes for codifiable tasks. Acemoglu and Autor (2011) formalise the assignment of tasks to skills and capital. Acemoglu and Restrepo (2018, 2019, 2020) separate displacement from reinstatement effects and estimate the employment effects of robots. Goos, Manning and Salomons (2014) and Autor and Dorn (2013) document job polarisation. These models are static or comparative-static.

**Dynamic and spatial task-space models.** Hodge (2025) defines an $n$-dimensional task space with time-varying "viable" and "automatable" subsets. This gives a conceptual micro-foundation for displacement and reinstatement in which nearby tasks are affected similarly, but it offers no formal results or estimation. Charalampidis (2024) embeds task-based automation in New Keynesian models and studies how nominal and real frictions shape the transition to a permanent automation shock. He finds that price rigidities increase labour displacement and reduce transitional gains.

Diffusion equations have been used for technology adoption across space. Comin, Dmitriev and Rossi-Hansberg (2012) estimate that diffusion slows with distance from adoption leaders. Knez (2023) adapts a diffusion equation to a space of implementation costs proxied by relative wages, and explains uneven development across countries.

TTE shares the task-space representation with Hodge (2025), dynamics and frictions with Charalampidis (2024), and the diffusion structure with Comin, Dmitriev and Rossi-Hansberg (2012) and Knez (2023). It differs from them in three ways:

1. Its diffusion acts over *task attributes* within a sector, not over geography or countries.
2. Its equation is second-order (telegraph-type) rather than first-order, so spillovers travel at a finite speed.
3. Its potential is derived from a sector-specific cost frontier and calibrated to firm-level adoption.

**Technology diffusion.** The S-shaped diffusion of new technologies is classic (Griliches, 1957; Mansfield, 1961; Bass, 1969; Geroski, 2000), and adoption lags are long and heterogeneous (Comin and Hobijn, 2010). In logistic models, adoption speed is proportional to adopters times non-adopters. The overdamped free-energy TTE equals such a law exactly, with its target set by costs (Proposition 1). We therefore use a Mansfield–Griliches specification as an empirical benchmark (Section 5.3).

**Adjustment costs, investment and metric dynamics.** Convex adjustment costs make factor demand sluggish (Lucas, 1967; Gould, 1968; Hamermesh and Pfann, 1996; Hall, 2004). Irreversibility and uncertainty create option values (Abel and Eberly, 1994; Dixit and Pindyck, 1994). Measuring adjustment costs in the Fisher–Shahshahani metric is standard in evolutionary dynamics, where it turns the replicator equation into a gradient flow (Shahshahani, 1979; Hofbauer and Sigmund, 1998). We use the same metric for automation shares.

**Discrete choice and bounded rationality.** The logit rule arises from random-utility maximisation (McFadden, 1974). Equivalently, it arises from minimising expected cost minus an entropy term (Anderson, de Palma and Thisse, 1992; Mattsson and Weibull, 2002). SCS uses a probit rule, which is numerically close to the logit after rescaling (Amemiya, 1981).

**Econophysics.** Mantegna and Stanley (1995, 2000) and Kleinert (2009) brought statistical-physics tools into finance, and Farmer and Foley (2009) argued for richer dynamical models of the economy. TTE applies variational field methods to production. Its Lagrangian is built from an economically interpreted cost structure and is calibrated to sector data.

**Bangladesh RMG automation.** Institutional studies document employment losses from technological upgrading (BLF, BRAC University and Solidaridad, 2025), a declining female share of the workforce (BRAC University, ETI Bangladesh and GIZ, 2023), and the risk of large female job losses by 2041 (CPD, 2026). SCS (Prince, Tabassum and Jahan, 2026) estimates the first task-level cost frontier for the sector.

**Table 1. Positioning of TTE relative to closely related frameworks.**

| Framework | State space | Dynamics | Adoption timing | Spillovers | Calibration |
|---|---|---|---|---|---|
| Autor, Levy and Murnane (2003) | Occupations | Static | No | No | US occupational data |
| Acemoglu and Restrepo (2018, 2019) | Task continuum | Comparative static | No | No | Theory / US data |
| Hodge (2025) | $n$-dimensional task space | Moving subset boundaries (conceptual) | Not derived | Similar tasks affected similarly | None |
| Charalampidis (2024) | Task-based NK economy | Dynamic general equilibrium with frictions | Aggregate transition path | No | Theory / simulation |
| Comin, Dmitriev and Rossi-Hansberg (2012); Knez (2023) | Geographic or cost space | Diffusion (first-order) | Yes | Yes (distance decay) | Cross-country |
| SCS (Prince, Tabassum and Jahan, 2026) | Task space $\Omega\subset\mathbb{R}^3$ | Static (comparative statics in $t$) | Parity year only | No | Bangladesh RMG |
| **TTE (this paper)** | **Field over $\Omega\times\mathbb{R}_{\ge0}$** | **Second-order dissipative (variational)** | **Closed form** | **Finite speed $(D/m)^{1/2}$** | **Bangladesh RMG (first application)** |

# 3. The TTE Model

## 3.1 Task space and cost primitives (general form)

Production is decomposed into tasks. A task is a point $x=(x_1,x_2,x_3)$ of a compact task space $\Omega\subset\mathbb{R}^3$, where $x_1$ is intensity, $x_2$ complexity and $x_3$ skill requirement. The theory works for any finite number of attributes. Per-hour costs of automated and manual execution are log-linear in task attributes:

$$c_A(x,t)=\bar c_A(t)\,e^{\phi x_1+\delta_1x_2+\delta_2x_3},\qquad c_L(x,t)=\bar c_L(t)\,e^{\eta_0x_1+\eta_1x_2+\eta_2x_3}.\qquad (1)$$

The log cost advantage of automation is then

$$\Delta(x,t)\equiv\ln\frac{c_L}{c_A}=\psi(t)-R(x),\qquad R(x)=n\cdot x,\qquad \psi(t)=\ln\frac{\bar c_L(t)}{\bar c_A(t)},\qquad (2)$$

where $n=(\phi-\eta_0,\ \delta_1-\eta_1,\ \delta_2-\eta_2)$ is the normal vector of the automation frontier and $\psi(t)$ is its offset. The SCS decision rule is $D(x,t)=\mathbf{1}[R(x)<\psi(t)]$. Under the routine-biased conditions $\delta_1>\eta_1$ and $\delta_2>\eta_2$, complexity and skill protect tasks.

For the Bangladesh RMG calibration (Section 5), SCS estimates give $n=(-0.1395,\,0.1768,\,0.1176)$. For medium factories, $\psi=-0.4044$ under the 2023 minimum wage and $-0.0969$ under the December 2026 wage, and $\psi$ then drifts by $g=+0.074$ per year.

## 3.2 One primary field and three derived fields

TTE is a *single-primary-field* model. The automation share $A(x,t)\in(0,1)$, or equivalently its log-odds $\theta=\ln[A/(1-A)]$, is the only field with its own dynamics. Three economic fields are derived from it through constitutive relations.

**Table 2. Fields of the TTE model.**

| Field | Name | Definition | Units | Status |
|---|---|---|---|---|
| $A(x,t)$ | Automation density | Share of task $x$'s output executed by machines | dimensionless | Primary, dynamical |
| $L(x,t)$ | Labour density | $L=N(x)\,[1-A]$, with $N$ the labour requirement at zero automation | workers | Derived |
| $K(x,t)$ | Capital density | $K=k(x)\,A$, with $k$ the capital requirement at full automation | currency | Derived |
| $H(x,t)$ | Economic health | Relative unit-cost saving versus all-manual execution, $H=A\,(1-e^{-\Delta})$ | share of $c_L$ | Derived |

We deliberately keep only one primary field. An earlier draft treated all four as independent dynamical fields coupled by a bilinear potential, and that system has no stable equilibrium (Appendix C). Natural extensions add independent dynamics for labour (retraining mobility, reinstatement) or capital (vintages). We discuss these in Section 8.3.

## 3.3 The static potential: bounded-rationality free energy

Firms observe costs with noise and do not switch whole tasks at cost parity. Following the free-energy representation of logit choice (Anderson, de Palma and Thisse, 1992; Mattsson and Weibull, 2002), define for each task

$$V(A;x,t)=-A\,\Delta(x,t)+s\,\big[A\ln A+(1-A)\ln(1-A)\big],\qquad s>0.\qquad (3)$$

The first term is the expected log unit cost relative to all-manual execution, $A\ln c_A+(1-A)\ln c_L-\ln c_L=-A\Delta$, where $A$ is read as a probability or population share. The second term is $-s$ times the binary entropy, and $s$ measures bounded rationality in units of log cost. Then

$$V'(A)=-\Delta+s\ln\frac{A}{1-A}=s\,(\theta-\theta^*),\qquad \theta^*=\frac{\psi(t)-R(x)}{s},\qquad V''(A)=\frac{s}{A(1-A)}\ge4s.\qquad (4)$$

$V$ is strictly convex in $A$, and its unique minimiser is the logit rule $A^*=\Lambda(\theta^*)=[1+e^{-(\psi-R)/s}]^{-1}$. Because $dA/d\theta=w(\theta)\equiv A(1-A)$, the derivative with respect to the log-odds is $dV/d\theta=s(\theta-\theta^*)\,w(\theta)$, not $s(\theta-\theta^*)$. The geometry introduced next handles this factor exactly.

## 3.4 The Principle of Least Economic Action with dissipation

**Principle 1 (task decomposition).** Output is produced by tasks distributed over $\Omega$, and the task is the unit of economic decision.

**Principle 2 (least economic action with dissipation).** The automation field makes the economic action stationary, subject to the generalised forces of adjustment friction:

$$S[\theta]=\int_0^T\!\!\int_\Omega\Big[\tfrac{m}{2}\,w(\theta)\,\theta_t^2-\tfrac{D}{2}\,w^*\lvert\nabla\varphi\rvert^2-V\big(A(\theta)\big)\Big]dx\,dt,\qquad \mathcal R=\int_\Omega\tfrac{\mu}{2}\,w(\theta)\,\theta_t^2\,dx,\qquad (5)$$

with $\dfrac{\delta S}{\delta\theta}=\dfrac{\partial\mathcal R}{\partial\theta_t}$. Here $\varphi=\theta-\theta^*$ is the deviation from cost-justified adoption, and $w^*=w(\theta^*)$ is the weight evaluated at the cost-justified share.

**Why this metric.** Since $w\,\theta_t^2=A_t^2/[A(1-A)]$, the inertia and friction terms measure changes in the automation share with the Fisher–Shahshahani metric on shares (Shahshahani, 1979; Hofbauer and Sigmund, 1998). Economically, moving a given share of output from manual to automated execution costs relatively more when that move is a large *proportion* of what remains to be converted. Converting the first or last few lines of a task is relatively more disruptive than converting lines in the middle of the transition. Each term has a clear role:

- **Inertia, $\tfrac m2 w\theta_t^2$.** Investment pipelines (letters of credit, shipping, commissioning) make a rate of change persist.
- **Spillovers, $\tfrac D2 w^*\lvert\nabla\varphi\rvert^2$.** Technical knowledge, suppliers and technicians are shared between neighbouring tasks. Because the term acts on deviations from cost-justified adoption, it does not distort the cost-justified profile itself.
- **Free energy, $V$.** The bounded-rationality cost comparison (3).
- **Friction, $\mathcal R$.** Hiring, firing, retraining and reorganisation dissipate resources in proportion to the speed of change.

**Interpretation.** Hamilton's principle asserts that the action is stationary, not that it is minimised, and the action of a dissipative system is not itself a cost. The economic content of Principle 2 lies in the equations it generates and in the dissipation identity of Theorem 2.

## 3.5 Governing equations: exact free-energy TTE and its linear-quadratic form

**Proposition 1 (free-energy TTE).** Applying the Euler–Lagrange–Rayleigh operator to (5) and dividing by $w>0$ gives

$$m\,\theta_{tt}+\tfrac{m}{2}(1-2A)\,\theta_t^2+\mu\,\theta_t+s\,(\theta-\theta^*)-\frac{D}{w}\nabla\!\cdot\!\big(w^*\nabla\varphi\big)=0,\qquad \partial_\nu\varphi=0\ \text{on}\ \partial\Omega.\qquad (6)$$

**(a) Overdamped limit.** As $m\to0$, with a spatially uniform deviation, (6) is *exactly* linear:

$$\theta_t=-\frac{\theta-\theta^*}{\tau},\qquad \tau=\frac{\mu}{s},\qquad\text{equivalently}\qquad A_t=-\frac{A(1-A)}{\mu}V'(A)=\frac{s}{\mu}A(1-A)(\theta^*-\theta).\qquad (7)$$

This is a logistic diffusion law (Griliches, 1957; Mansfield, 1961) whose target is set by the free-energy cost comparison.

**(b) Linear-quadratic (LQ) form.** Drop the velocity-squared term, which is second order. Where $w^*$ varies slowly, so that $w\approx w^*$ and $\nabla\ln w^*$ is small, (6) reduces to the forced damped Klein–Gordon (telegraph) equation

$$m\,\varphi_{tt}+\mu\,\varphi_t-D\,\nabla^2\varphi+s\,\varphi=-m\,\theta^*_{tt}-\mu\,\theta^*_t-D\,(\nabla\ln w^*)\cdot\nabla\varphi.\qquad (8)$$

With linear $\psi(t)=\psi_0+gt$, the right-hand side is the constant $-\mu g/s$, plus a drift term that vanishes where $w^*$ is constant.

*Proof.* See Appendix A.1. ∎

Proposition 1 resolves the relation between the free energy and the dynamics. The calibration in Section 5 uses the overdamped, spatially uniform case, which is the *exact* free-energy model (7). The LQ equation (8) is the linearisation used for inertia and spillovers. Along the moving solution, the omitted term has magnitude at most $\tfrac m2(g/s)^2$. With the calibrated values ($g/s=0.138$), this is below $0.01\,m$. Numerically, the free-energy and LQ adoption paths differ by at most 0.005 in adoption share, even with damping as low as $\zeta=0.5$ (Section 5.3).

**Derived quantities.** The dynamics depend on four derived quantities:

- the adoption time constant $\tau=\mu/s$;
- the spillover signal speed $c=(D/m)^{1/2}$;
- the static screening length $\lambda=(D/s)^{1/2}$;
- the damping ratio $\zeta=\mu/[2(ms)^{1/2}]$.

## 3.6 Forward-looking target: the planning horizon

Automation is an investment with a multi-year life. SCS amortises machines over seven years. We therefore allow the target to reflect the average cost advantage over a planning horizon $h\ge0$:

$$\theta^*_h(x,t)=\frac{\psi_h(t)-R(x)}{s},\qquad \psi_h(t)=\frac1h\int_t^{t+h}\psi(u)\,du\ (h>0),\qquad \psi_0\equiv\psi.\qquad (9)$$

With perfect foresight, $\psi_h$ incorporates announced wage revisions before they take effect. For linear $\psi$, $\psi_h(t)=\psi(t+h/2)$. The myopic SCS comparison is $h=0$. The horizon enters only through $\theta^*$, so all results below hold with $\psi$ replaced by $\psi_h$.

## 3.7 Parameters

**Table 3. TTE parameters (general) and the values used in the RMG calibration.**

| Symbol | Meaning | Units | RMG calibration |
|---|---|---|---|
| $n$ | Frontier normal vector | log cost per task unit | $(-0.1395,0.1768,0.1176)$, SCS Table 5 |
| $\psi(t)$ | Frontier offset (medium stratum) | log cost | $-1.2625$ (2014–18), $-0.8507$ (2019–23), $-0.4044$ (2024–26), $-0.0969$ (Dec 2026), then $+0.074$/yr |
| $s$ | Bounded rationality | log cost | estimated |
| $h$ | Planning horizon | years | estimated |
| $\tau=\mu/s$ | Adoption time constant | years | fixed at 1.0 (sensitivity 0.5–2.0) |
| $\zeta$ | Damping ratio | — | overdamped baseline; 0.5–2 sensitivity |
| $c=(D/m)^{1/2}$ | Spillover signal speed | task units/yr | illustrative 1.0 |
| $W_i$, $f_i$ | Manual workers and female share in task $i$ | workers, share | SCS Table 3 (4.20 M workers, 2.253 M women) |

The pre-2023 offsets are reconstructed from the SCS 2023 value by stepping back through the statutory minimum-wage revisions (BDT 5,300 in 2013, 8,000 in 2018, 12,500 in 2023, 17,000 in 2026). We use the wage-step convention SCS applies to its 2023–2026 shift, $\ln(17{,}000/12{,}500)=0.3075$.

# 4. Theoretical Results

Each result states whether it is exact for the free-energy model, local, or a property of the LQ approximation. Proofs are in Appendix A.

**Three distinct claims.** We separate (i) *mathematical* properties of the dynamical system (existence, stability, convergence), (ii) the *economic interpretation* of its equilibrium (the bounded-rationality cost-minimising allocation of SCS), and (iii) *empirical* evidence that firms follow these dynamics. Theorems 1–6 establish (i) and connect it to (ii). They do not establish (iii). Convergence of the equations to the SCS allocation does not show that actual firms converge to an optimal allocation. That is an empirical question, and Section 5 addresses it only partially.

**Theorem 1 (static limit; exact).** With frozen costs, the unique equilibrium of (6) is $\theta=\theta^*$, that is,

$$A_\infty(x)=\Lambda\!\Big(\frac{\psi-R(x)}{s}\Big).\qquad (10)$$

As $s\to0^+$, $A_\infty\to\mathbf 1[R(x)<\psi]$ away from the hyperplane, and $A_\infty=\tfrac12$ on $R(x)=\psi$. This is the SCS decision rule and frontier. For finite $s$, (10) is the logit counterpart of the SCS probit rule, with $s\approx\sigma/1.7$ under the usual scaling (Amemiya, 1981).

*Proof.* At an equilibrium, $\theta_t=0$. Multiply the stationary form of (6) by $w^*\varphi$ and integrate. With $\partial_\nu\varphi=0$ this gives $D\int w^*\lvert\nabla\varphi\rvert^2+s\int w^*\varphi^2\cdot(w/w^*)=0$, hence $\varphi\equiv0$. The limit follows from $\Lambda(z/s)\to\mathbf 1[z>0]$ for $z\ne0$. ∎

**Theorem 2 (dissipation and stability).** Let costs be frozen and $m,\mu,s>0$, $D\ge0$.

(a) *Exact, overdamped.* For the spatially uniform free-energy dynamics (7), every solution converges exponentially to $\theta^*$ at rate $1/\tau$, and $A$ remains in $(0,1)$.

(b) *Exact, inertial: energy identity.* For smooth solutions of (6) that remain in $(0,1)$, the energy $E=\int[\tfrac m2w\theta_t^2+\tfrac D2w^*\lvert\nabla\varphi\rvert^2+V]\,dx$ satisfies $dE/dt=-\mu\int w\theta_t^2\,dx\le0$. The equilibrium is locally exponentially stable. Global convergence in the inertial case requires the trajectory to stay in the interior. This is not automatic: with enough kinetic energy the share can reach 0 or 1 in finite time. We therefore do not claim it.

(c) *LQ model.* For initial data in $H^1(\Omega)\times L^2(\Omega)$, the homogeneous LQ equation (8) with constant $w^*$ and Neumann conditions has a unique global solution. Its energy $\int[\tfrac m2\varphi_t^2+\tfrac D2\lvert\nabla\varphi\rvert^2+\tfrac s2\varphi^2]$ decays exponentially. Each Neumann eigenmode, with eigenvalue $\kappa\ge0$, solves $m\lambda^2+\mu\lambda+s+D\kappa=0$, whose roots have negative real parts.

*Remark (time-varying costs).* When $\theta^*$ moves, the forcing does work on the system, and energy need not decrease monotonically. The relevant attractor is the moving solution of Theorem 3.

**Theorem 3 (moving frontier and closed-form lead or lag).** Let $\psi(t)=\psi_0+gt$ with $g>0$ and horizon $h\ge0$. For the overdamped free-energy model (exactly) and for the LQ model (exactly), the attracting solution is

$$\theta_p(x,t)=\frac{\psi(t+\ell)-R(x)}{s},\qquad \ell=\frac h2-\tau,\qquad (11)$$

and all solutions converge to it exponentially. Its adoption front $\{A=\tfrac12\}$ is the hyperplane $R(x)=\psi(t+\ell)$. The front moves along $n/\lVert n\rVert$ at speed $v=g/\lVert n\rVert$, and task $x$ crosses majority automation at

$$t^*(x)=t_0+\frac{R(x)-\psi_0}{g}-\ell.\qquad (12)$$

For the inertial free-energy model, (11) holds up to a correction of order $m(g/s)^2/s$ in $\theta$, which is negligible at calibrated values. Equation (12) describes the attracting solution. A particular trajectory differs from it by an exponentially decaying transient. In the RMG calibration, $\lVert n\rVert=0.2541$, so $v=0.291$ task units per year.

**Theorem 4 (heterogeneous timing; permanent labour zone).** Along the attracting solution, $\partial t^*/\partial x_j=n_j/g$. Under the routine-biased conditions, timing rises with complexity and skill and falls with intensity. In the RMG calibration the effects are $+2.39$, $+1.59$ and $-1.89$ years per task unit respectively. If $\psi(t)$ rises only to a finite limit $\psi_\infty$, tasks with $R(x)>\psi_\infty$ never reach majority automation.

*Remark.* Strictly rising labour costs and falling automation costs do not by themselves guarantee a crossing, because the cost gap may shrink towards a positive limit. A crossing requires the cost ratio to exceed $e^{R(x)}$ at some finite time, as in Assumption (A) of SCS. Because intensity enters with a negative sign, displacement in this task space follows a gradient rather than strict polarisation.

**Theorem 5 (local oscillation criterion).** Linearising (6) around equilibrium ($\theta=\theta^*$, $\theta_t=0$) gives exactly the LQ equation, because the velocity-squared term is second order. Hence mode $\kappa$ is locally underdamped if and only if $\mu^2<4m(s+D\kappa)$. For a small uniform step in the cost ratio, $\theta$ overshoots if and only if $\zeta<1$, by the fraction $\exp(-\pi\zeta/\sqrt{1-\zeta^2})$. This criterion is local. For finite steps, the nonlinear free-energy response differs slightly: 16.1% overshoot in $A$, against 15.2% in the LQ model, for $\zeta=0.5$ and the December 2026 step (Section 5.3).

**Theorem 6 (finite-speed propagation; LQ).** For $m,D>0$, the principal part of (8) is $m\partial_t^2-D\nabla^2$, so disturbances propagate with finite speed

$$c=(D/m)^{1/2}.\qquad (13)$$

A localised change in $\theta^*$ supported in $B_r(x_0)$ cannot affect tasks outside $B_{r+ct}(x_0)$ at time $t$ (Courant and Hilbert, 1962; Evans, 2010). Damping and the $s\varphi$ term attenuate disturbances without changing $c$. In steady state, the response of $-D\nabla^2\varphi+s\varphi=$ (source) to a localised source decays over the screening length

$$\lambda=(D/s)^{1/2}.\qquad (14)$$

As $m\to0$, propagation becomes instantaneous but exponentially weak at distance. The second-order (telegraph) structure, inherited from investment-pipeline inertia, is what makes spillover delays proportional to task-space distance a testable prediction.

# 5. First Calibration: Bangladesh RMG

## 5.1 Data

We use the public SCS calibration dataset distributed with the replication package `scs-model` v0.1.0 (Prince, Tabassum and Jahan, 2026). It contains coordinates, observed industry adoption rates (iFactory, 2026; BLF, BRAC University and Solidaridad, 2025), workforce shares (of 4.20 million workers) and female shares (of 2.253 million women) for 12 canonical RMG tasks. It also contains the published cost parameters, frontier offsets and policy shifts.

**Table 4. The 12 SCS tasks: coordinates, automation index, observed and fitted adoption (mid-2026).**

| # | Task | Stage | $x_1$ | $x_2$ | $x_3$ | $R_i$ | Observed | TTE fitted | Female | Workforce |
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

*Source:* SCS task inventory (Prince, Tabassum and Jahan, 2026, Table 3) and this paper.

## 5.2 Estimation and identification

For each task, we solve the uniform-mode equation from an equilibrium start in 2014 along the offset path of Table 3. We then fit mid-2026 adoption ($t_{\text{obs}}=2026.45$) by nonlinear least squares on the logit scale. Because $\theta^*$ is affine in $x$, the deviation is spatially uniform along this path. Spillovers therefore play no role in the task-level calibration. By Proposition 1(a), the overdamped specification *is* the free-energy model.

A single cross-section identifies $s$, from the dispersion of adoption across $R_i$, and an *effective* frontier offset, from its level. It cannot separate the lag $\tau$ from the horizon $h$. We therefore fix $\tau=1$ year, a typical import-and-commissioning lead time, and estimate $(s,h)$. The damping ratio $\zeta$ and the speed $c$ are not identified.

**Table 5. Calibration results (12 tasks, mid-2026).**

| Specification | $\tau$ | $\hat s$ [95% bootstrap CI] | $\hat h$, yr [95% CI] | Logit $R^2$ | RMSE$_A$ | AIC |
|---|---|---|---|---|---|---|
| **Forward-looking TTE (main)** | 1.0 | 0.535 [0.453, 0.716] | 3.65 [0.24, 7.00†] | 0.804 | 0.142 | −7.57 |
| Myopic TTE ($h=0$) | 1.0 | 0.670 (SE 0.108) | 0 | 0.732 | 0.165 | −5.81 |
| Sensitivity | 0.5 | 0.535 | 2.61 | 0.804 | 0.142 | −7.57 |
| Sensitivity | 2.0 | 0.535 | 5.85 | 0.804 | 0.142 | −7.57 |

*Notes:* Pairs bootstrap over tasks, 1,000 draws, all converged. † The upper bound of $h$ (7 years, the machine life) binds in 6.4% of draws, and the lower bound (0) in 2.4%. AIC $=n\ln(\text{SSE}/n)+2k$, $n=12$. The fit is invariant to $\tau$ because $h$ adjusts to hold the net lead constant.

**The forward shift and its interpretation.** In mid-2026, the fitted model places the effective frontier offset at $-0.169$ (95% CI $[-0.436,\,0.000]$), against the myopic $-0.404$. The offset lies above the myopic value in 96.0% of bootstrap draws, so the forward shift is robust to which tasks enter the sample. Its size is imprecise: the horizon interval spans almost the whole admissible range. We interpret the shift as an *effective forward displacement* of the frontier. Rational anticipation of the December 2026 wage revision is one hypothesis consistent with it. Others are equally consistent with a single cross-section:

- investment cycles of factories that upgraded for reasons unrelated to wages;
- technology-specific incentives, such as buyer traceability mandates for RFID;
- easier financing for large export groups;
- an SCS offset calibration that is conservative in level.

The discriminating test is dynamic: anticipation implies that adoption rises *before* the effective dates of announced wage revisions (Prediction P2).

## 5.3 Robustness

**Model comparison.** Table 6 compares TTE with benchmarks, both in-sample and by leave-one-task-out (LOO) prediction.

**Table 6. Model comparison: in-sample fit and leave-one-task-out (LOO) prediction.**

| Model | $k$ | Logit $R^2$ | RMSE$_A$ | AIC | LOO RMSE$_A$ | LOO RMSE (logit) | LOO Spearman |
|---|---|---|---|---|---|---|---|
| (a) Forward-looking TTE $(s,h)$ | 2 | 0.804 | 0.142 | −7.57 | 0.161 | 0.697 | 0.66 |
| (b) Myopic TTE $(s)$ | 1 | 0.732 | 0.165 | −5.81 | 0.167 | 0.747 | 0.78 |
| (c) Static logit on $R$ $(a,s)$ | 2 | 0.804 | 0.142 | −7.57 | 0.161 | 0.697 | 0.66 |
| (d) Mansfield–Griliches diffusion $(a,b)$ | 2 | 0.835 | 0.129 | −9.64 | 0.146 | 0.642 | 0.57 |
| (e) Unconstrained logit on $(x_1,x_2,x_3)$ | 4 | 0.934 | 0.072 | −16.71 | 0.122 | 0.637 | 0.83 |

*Notes:* (d) uses $A_i=\Lambda(a+b\,(t_{\text{obs}}-T_i))$, where $T_i$ is task $i$'s myopic cost-parity date on the offset path. (e) is ordinary least squares on logit adoption.

Three conclusions follow, and we state them plainly.

1. **TTE is not distinguishable from a static logit in the cross-section.** Model (a) coincides with model (c), both in-sample and in every LOO fold, to machine precision. The planning horizon reinterprets the logit intercept as a forward shift of the frontier. It adds no cross-sectional fit beyond that, although it does improve on the myopic model (b).
2. **A conventional diffusion benchmark fits slightly better in levels.** Model (d) has lower in-sample and LOO error. It ranks tasks worse, however (LOO Spearman 0.57), because four tasks share the same parity date, December 2026.
3. **The unconstrained logit fits best but contradicts cost theory.** Model (e) estimates a *positive* effect of skill on adoption (+0.318), whereas SCS cost estimates imply that skill delays automation. This sign reversal is the empirical nuance SCS already reported: structured digital tasks such as CAD marking and computerised knitting have diffused faster than costs alone predict.

TTE's value is therefore not superior cross-sectional fit. It lies in four structural features: theory-consistent signs, an explicit link from costs and policy to timing, projections under counterfactual cost paths, and testable dynamic predictions (Section 7). Dynamic data are needed to compare TTE with diffusion models on their dynamic predictions.

**Residuals by stage.** Mean residuals (observed minus fitted share) are:

| Stage | Tasks | Mean residual |
|---|---|---|
| Cutting | 1, 2, 5 | +0.07 |
| Knitting | 3 | +0.21 |
| Sewing | 4, 7, 11 | +0.00 |
| Finishing/packing | 6, 8, 12 | −0.14 |
| Washing/QC | 9, 10 | +0.00 |

Structured digital tasks are adopted faster than predicted, and low-wage (Grade 4) finishing and packing tasks more slowly. This is consistent with the SCS reading that low helper wages reduce the urgency to automate.

**Task selection.** Across LOO refits, $\hat s$ ranges from 0.502 to 0.558, $\hat h$ from 2.40 to 4.89 years, and the effective offset from $-0.256$ to $-0.100$. Projected 2041 displacement ranges from 2.63 to 2.80 million. The most influential tasks are CAD marker making (task 1) and RFID packing (task 6).

**Workforce weights.** With the 12 workforce shares perturbed randomly (Dirichlet, coefficient of variation about 20%, 2,000 draws), the 5–95% range of 2041 displacement is 2.61–2.78 million, and the female share of displacement ranges from 49.2% to 54.0%.

**Free-energy vs LQ dynamics.** Simulating the exact inertial free-energy equation (6) alongside its LQ form (8) along the full 2014–2041 path, the largest difference in any task's adoption share is 0.005 for $\zeta=0.5$ and 0.001 for $\zeta=1$.

![Figure 1. Observed versus TTE-fitted automation adoption for the 12 SCS tasks (mid-2026), main specification.](out/fig_tte1_fit.png){width=6.3in}

![Figure 2. Bootstrap distributions (1,000 pairs-bootstrap draws) of the planning horizon $h$ (left) and of the effective frontier offset in mid-2026 (right; the dashed line marks the myopic SCS offset $-0.404$).](out/fig_tte8_bootstrap.png){width=6.3in}

![Figure 3. Leave-one-task-out predicted versus observed adoption for the five models of Table 6.](out/fig_tte9_loo.png){width=5.6in}

# 6. Dynamic Results for the Bangladesh RMG Sector

All projections below use the main specification. They are conditional on the SCS cost path, constant output and no new-task creation.

## 6.1 Adoption paths and crossing years

Figure 4 shows fitted adoption from 2014 to 2041. Each wage revision produces a kink in adoption *before* its effective date, because of the planning horizon. Table 7 reports projected adoption and the year in which each task reaches majority automation.

![Figure 4. TTE automation share $A_i(t)$ for the 12 SCS tasks, 2014–2041, medium factories. Dashed lines mark the effective dates of minimum-wage revisions; the dotted line marks the observation date.](out/fig_tte2_paths.png){width=6.3in}

**Table 7. Projected automation share and majority-automation crossing year (medium factories, baseline).**

| Task | $R_i$ | 2026 | 2028 | 2031 | 2036 | 2041 | Crosses $A=\tfrac12$ |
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

*Notes:* Crossing years after 2041 come from the closed form (12), with $\ell=\hat h/2-\tau=0.83$ years. In the drift regime, (12) matches the numerical solution to 0.01 years. Crossing years inherit the uncertainty of the effective offset: in the drift regime, a shift of $\delta$ in the offset moves every crossing by $-\delta/g$ years.

The crossing sequence follows $R_i$, as Theorem 3 requires. Two female-dominated tasks sit immediately next to the 2026 frontier: trimming and pressing (72% female) and pocket welting and hemming (66% female). Both cross majority automation in 2027 in the main specification.

## 6.2 The moving frontier

The realised front ($A=\tfrac12$) tracks the static SCS line. It is slightly behind the line at the December 2026 step, and ahead of it during the drift regime, by $\ell g=0.06$ log points. It advances at 0.29 task units per year, so it takes about 3.4 years to move one task unit.

![Figure 5. Static SCS frontier $R=\psi(t)$ (solid) and realised TTE front $A=\tfrac12$ (dashed) in the complexity–skill plane at intensity $x_1=8$, for December 2026, 2031 and 2036. Task markers are placed at their own coordinates; marker area is proportional to workforce share.](out/fig_tte7_frontier.png){width=6.3in}

## 6.3 Gross automated task volume and gender exposure

At constant output, the manual task volume of task $i$ automated after the observation date is $\Delta W_i(t)=W_i[A_i(t)-A_i(t_{\text{obs}})]/[1-A_i(t_{\text{obs}})]$, measured in worker-equivalents. Its female component is $f_i\Delta W_i$.

This quantity is **gross automated task volume, not job loss or unemployment.** It ignores three things: output growth, which would re-employ workers; the creation of new labour-intensive tasks, which reinstates labour (Acemoglu and Restrepo, 2019); and reallocation of workers between tasks and sectors.

**Table 8. Gross automated manual task volume after mid-2026 (millions of worker-equivalents, constant output), medium-factory baseline, with 95% bootstrap intervals.**

| Year | Total | Women | Women's share | Myopic TTE, total | SCS static exposure, total (women) |
|---|---|---|---|---|---|
| 2028 | 0.52 | 0.26 | 50.4% | 0.49 | 2.44 (1.23) |
| 2031 | 1.16 [0.97, 1.32] | 0.59 [0.50, 0.67] | 50.5% | 1.08 | 2.44 (1.23) |
| 2036 | 2.02 | 1.03 | 51.0% | 1.78 | 2.69 (1.30) |
| 2041 | 2.70 [2.32, 2.96] | 1.40 [1.20, 1.53] | 51.7% | 2.40 | 3.02 (1.49) |

![Figure 6. TTE gross automated task volume (solid; manual work automated after mid-2026) versus SCS static exposure (dashed steps; all workers in tasks below the frontier), total and female, 2026–2041.](out/fig_tte3_displacement.png){width=6.3in}

The two measures answer different questions. SCS *exposure* counts every worker in a task once the task becomes cost-justified. TTE measures how much of that work is actually automated, and when. By 2031, the year by which SCS projects 2.44 million workers exposed, TTE projects 1.16 million worker-equivalents of manual task volume automated, or 48% of the exposure. The gap arises because cost-justified tasks are automated gradually and incompletely.

By 2041, the female component reaches 1.40 million worker-equivalents, which equals 62% (bootstrap range 53–68%) of the current female RMG workforce. This is a measure of gross task-volume exposure, not a forecast of female unemployment. It is nonetheless of the same order as the Centre for Policy Dialogue's warning that up to 60% of female RMG employment faces displacement pressure by 2041 (CPD, 2026). TTE's 2041 total of 2.70 million is well above CPD's estimate of 1.22 million *net* job losses. This is expected, because CPD's figure is net of output growth and new tasks, while TTE's is a gross upper envelope.

## 6.4 Economic health: a J-curve

The sector health index $\mathcal H(t)=\sum_i w_iA_i(1-e^{-\Delta_i})$ measures the realised unit-cost saving as a share of manual cost. It rises from $-0.18$ in mid-2026 to $-0.02$ in 2028, $+0.05$ in 2031, $+0.20$ in 2036 and $+0.35$ in 2041, crossing zero around 2029. Early health is negative because the model's forward-looking firms automate tasks that are not yet cost-justified at current prices. This is a task-level analogue of the productivity J-curve of general-purpose technologies (Brynjolfsson, Rock and Syverson, 2021). The J-curve depends on the forward-shift interpretation of Section 5.2.

## 6.5 Factory size and policy scenarios

**Table 9. Majority-automation crossing year by stratum and policy, and gross automated volume in 2031 and 2041.**

| Task | Medium | Small | Large | Duty/TTI exemption (+0.1075) | Grid/BESS (+0.0248) | Automation surcharge (−0.0593) |
|---|---|---|---|---|---|---|
| CNC Fabric Cutting | 2026.9 | 2029.3 | before 2026 | 2026.5 | 2026.8 | 2027.3 |
| Trimming & Pressing | 2027.1 | 2029.6 | before 2026 | 2026.6 | 2027.0 | 2027.5 |
| Pocket Welting/Hemming | 2027.5 | 2030.3 | before 2026 | 2026.9 | 2027.4 | 2028.1 |
| Laser Denim Washing | 2031.2 | 2034.4 | 2028.6 | 2029.8 | 2030.9 | 2032.0 |
| AI Vision Quality Check | 2038.1 | after 2041 | 2035.3 | 2036.6 | 2037.7 | 2038.9 |
| Multi-Panel 3D Sewing | after 2041 | after 2041 | 2040.7 | after 2041 | after 2041 | after 2041 |
| Volume 2031, total (women), M | 1.16 (0.59) | 0.98 (0.49) | 1.32 (0.67) | 1.32 (0.67) | 1.20 (0.61) | 1.08 (0.54) |
| Volume 2041, total (women), M | 2.70 (1.40) | 2.46 (1.26) | 2.89 (1.51) | 2.83 (1.47) | 2.73 (1.41) | 2.63 (1.35) |

*Notes:* Policy shifts in $\psi$ are the SCS Table 9 values, applied from 2027.

In the drift regime, a permanent shift $\delta\psi$ moves every crossing by $\delta\psi/g$ years. Large factories run about 2.6–2.8 years ahead of medium factories, and small factories about 3.2 years behind. Full duty and TTI exemption brings crossings forward by about 1.4 years. A targeted automation surcharge delays them by about 0.8 years. TTE thus expresses the SCS policy levers as *time bought* for reskilling.

## 6.6 Overshooting and spillover waves (illustrative)

The damping ratio $\zeta$ and the spillover speed $c$ are not identified, so this subsection is illustrative.

**Overshooting.** For a frontier task and the December 2026 step with $\zeta=0.5$, adoption overshoots its new equilibrium by 15–16% and peaks about 3.6 years after the shock. With $\zeta\ge1$ there is no overshoot.

![Figure 7. Response of the automation share of a frontier task to the December 2026 wage step for $\zeta\in\{0.5,1,2,\infty\}$ (LQ model, $\tau=1$, $\hat s$).](out/fig_tte4_step.png){width=6.3in}

**Spillover waves.** Figures 8 and 9 show a localised technology shock centred on the AI vision QC task: a Gaussian bump of one unit in the cost-justified log-odds, width 1.0. The simulation uses $\hat s$, $\tau=1$, $\zeta=0.7$ and $c=(D/m)^{1/2}=1$ task unit per year, giving a screening length $\lambda=(D/s)^{1/2}=0.71$. Neighbouring tasks respond in order of task-space distance. Each reaches half its steady response at:

| Task | Distance (task units) | Time to half response (years) |
|---|---|---|
| Laser washing | 2.1 | 1.1 |
| Multi-panel sewing | 2.2 | 1.2 |
| Pocket welting | 2.9 | 1.6 |
| Cutting tasks | 3.4–5.0 | 2.0–3.2 |

The leading edge advances at 0.84 task units per year, within the bound $c=1$.

![Figure 8. Spillover wave from a localised technology shock centred on AI vision QC (star), at $t=0.5$, 1, 2 and 4 years (LQ model).](out/fig_tte5_wave.png){width=6.3in}

![Figure 9. Arrival-time map of the spillover wave with the 12 SCS tasks projected onto the complexity–skill plane.](out/fig_tte6_arrival.png){width=6.3in}

# 7. Falsifiable Predictions

- **P1 (ordering and spacing).** Tasks reach majority automation in increasing order of $R_i$, with spacing $(R_j-R_i)/g$ years.
- **P2 (anticipation vs omitted factors).** If the forward shift reflects anticipation, adoption and machine imports for near-frontier tasks rise between the *announcement* and the *effective date* of wage revisions. The response to the December 2026 revision should then be largely complete within about a year of it. If instead the shift reflects factory-specific investment cycles, financing or buyer mandates, adoption will not cluster around wage announcements. Its timing will correlate instead with credit conditions or buyer requirements. NBR customs records and factory panels can discriminate between the two.
- **P3 (gradient).** $\partial t^*/\partial x_j=n_j/g$: about 2.4 years of delay per task unit of complexity, 1.6 per unit of skill, and 1.9 years of advance per unit of intensity.
- **P4 (overshooting).** Where installation pipelines are long relative to adjustment friction ($\mu^2<4ms$), cost shocks should be followed by over-automation and partial reversal. Elsewhere, adjustment should be monotone.
- **P5 (spillover delay).** After a task-specific technology shock, adoption in neighbouring tasks rises with a delay of at least distance divided by $c=(D/m)^{1/2}$, with amplitude decaying over $(D/s)^{1/2}$. Staggered roll-outs identify $c$ and $D$.
- **P6 (stratum and gender).** Large factories run about 2.6–2.8 years ahead of medium factories, and small factories about 3.2 years behind. Women account for roughly half of gross automated volume, and their share rises as the front enters finishing, packing and sewing.

# 8. Discussion

## 8.1 Policy implications

Read with its caveats, TTE adds three things to the SCS policy analysis.

1. **It dates the risk.** In the main specification, the near-frontier female-dominated finishing and sewing tasks cross majority automation in 2027. This argues for starting reskilling now rather than in the medium term.
2. **It shows that announcements may matter.** If the forward shift reflects anticipation, effects begin when a policy becomes credible, not when it takes effect, and reskilling budgets should be released at announcement.
3. **It converts cost levers into time.** Each 0.074 log points of frontier shift equals one year of adoption timing. An annual frontier monitor built from public data (EPB, BERC, NBR, Minimum Wage Board) can therefore report years of lead time.

## 8.2 Limitations

1. **Identification.** A single 12-task cross-section identifies $s$ and an effective offset. It does not identify $\tau$, $h$, $\zeta$ or $D$ separately. The forward shift is robust in sign, but its size and interpretation are uncertain. The overshooting and spillover results are illustrative.
2. **No cross-sectional advantage.** In the cross-section, TTE does not fit better than a static logit or a diffusion benchmark (Table 6). Its claims rest on structure and on dynamic predictions that remain to be tested with panel data.
3. **Inherited data.** The calibration relies on SCS secondary-data task coordinates, a reconstructed 36-cell panel, and linear cost drift after 2026.
4. **Constant output, no new tasks, exogenous costs.** Automated task volume is gross, and wages and machine prices do not respond to automation.
5. **Inertial global behaviour.** Global convergence of the inertial free-energy model is not established, because shares can reach the boundary in finite time. Our inertial results are local.

## 8.3 Extensions

Several extensions are natural:

- **Labour mobility and reinstatement.** A continuity equation for labour, with retraining moving workers towards higher-complexity tasks and a source term for new tasks.
- **Stochastic TTE.** Langevin noise, yielding distributions of crossing times.
- **Multi-sector coupling** through labour and capital markets.
- **Anisotropic spillovers.** A spillover metric $D_{ij}$ that lets technology diffuse more easily along some task dimensions than others.
- **Forward-looking dynamics** derived from a discounted adjustment-cost problem, replacing the planning-horizon assumption.
- **Other sectors.** Electronics, automotive or food processing, where task-level cost schedules can be estimated in the same way.

# 9. Conclusion

This paper developed the Task-Technology Equilibrium model as a dynamic, sector-general generalisation of the Static Cost Substitution model. TTE treats automation as a field over task space, with dynamics derived from a dissipative least-action principle in the natural metric for shares. The resulting free-energy dynamics are exactly a cost-driven logistic diffusion law in the overdamped limit. With inertia, they are a damped Klein–Gordon equation plus a negligible velocity correction. We prove which results are exact and which are local: the SCS static limit, dissipation and stability, closed-form frontier timing, the heterogeneity gradient, the overshooting criterion, and finite-speed spillovers at $(D/m)^{1/2}$.

The first calibration, to Bangladesh's garment industry, finds adoption running ahead of the myopic cost frontier, consistent with anticipation of wage revisions but not proof of it. TTE dates the crossing of near-frontier female-dominated tasks to around 2027, laser washing to around 2031 and AI vision QC to around 2038, at constant output and conditional on the SCS cost path. It projects gross automated manual task volume of 1.16 million worker-equivalents by 2031 and 2.70 million by 2041, which is not a forecast of job losses. The framework does not yet beat simpler models on cross-sectional fit. Its contribution is a coherent, testable structure linking costs, policies, timing and spillovers, together with a clear list of the panel data needed to test it.

# Acknowledgements

The author thanks the co-authors of the SCS study, Sadia Tabassum and Mirza Khursed Jahan, and the HSTU Research Society for discussion and encouragement, and an anonymous pre-submission reviewer for comments on version 2.

# Data and Code Availability

All inputs come from the public SCS replication package `scs-model` v0.1.0 and the sources it documents. The TTE code reproduces every number, table and figure in this paper: `tte_sim.py` (calibration, projections, scenarios, spillover simulation), `tte_robustness.py` (bootstrap, model comparison, leave-one-out, weight sensitivity, free-energy vs LQ comparison) and machine-readable outputs. It is distributed in the `tte_paper/` folder of the SCS-Model replication repository (https://github.com/The-Studio-of-Sadiq/SCS-Model). An archived, versioned release with a DOI will accompany submission.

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

Charalampidis, N. (2024). Frictions and the diffusion of automation. *The Manchester School, 92*(2), 148–170. https://doi.org/10.1111/manc.12461

Comin, D., & Hobijn, B. (2010). An exploration of technology diffusion. *American Economic Review, 100*(5), 2031–2059.

Comin, D. A., Dmitriev, M., & Rossi-Hansberg, E. (2012). *The Spatial Diffusion of Technology* (NBER Working Paper No. 18534). National Bureau of Economic Research.

Courant, R., & Hilbert, D. (1962). *Methods of Mathematical Physics, Vol. II: Partial Differential Equations*. Interscience.

Dixit, A. K., & Pindyck, R. S. (1994). *Investment under Uncertainty*. Princeton University Press.

Efron, B., & Tibshirani, R. J. (1993). *An Introduction to the Bootstrap*. Chapman & Hall.

Evans, L. C. (2010). *Partial Differential Equations* (2nd ed.). American Mathematical Society.

Farmer, J. D., & Foley, D. (2009). The economy needs agent-based modelling. *Nature, 460*, 685–686.

Geroski, P. A. (2000). Models of technology diffusion. *Research Policy, 29*(4–5), 603–625.

Goldstein, H., Poole, C., & Safko, J. (2002). *Classical Mechanics* (3rd ed.). Addison-Wesley.

Goos, M., Manning, A., & Salomons, A. (2014). Explaining job polarization: Routine-biased technological change and offshoring. *American Economic Review, 104*(8), 2509–2526.

Gould, J. P. (1968). Adjustment costs in the theory of investment of the firm. *Review of Economic Studies, 35*(1), 47–55. https://doi.org/10.2307/2974406

Griliches, Z. (1957). Hybrid corn: An exploration in the economics of technological change. *Econometrica, 25*(4), 501–522.

Hall, R. E. (2004). Measuring factor adjustment costs. *Quarterly Journal of Economics, 119*(3), 899–927.

Hamermesh, D. S., & Pfann, G. A. (1996). Adjustment costs in factor demand. *Journal of Economic Literature, 34*(3), 1264–1292.

Hodge, S. (2025). *Modeling Automation in Task Space* (Undergraduate Research Fellowship Working Paper, 2024–25). Center for Markets and Economic Opportunity, Coles College of Business, Kennesaw State University.

Hofbauer, J., & Sigmund, K. (1998). *Evolutionary Games and Population Dynamics*. Cambridge University Press.

iFactory. (2026). *Bangladesh RMG Industry Digital Transformation Roadmap: Adoption Rates & Capex Benchmarks*. https://ifactoryapp.com/industries/textile-manufacturing/bangladesh-rmg-industry-digital-transformation

Kleinert, H. (2009). *Path Integrals in Quantum Mechanics, Statistics, Polymer Physics, and Financial Markets* (5th ed.). World Scientific.

Knez, K. (2023). Technology diffusion and uneven development. *Journal of Evolutionary Economics, 33*(4), 1171–1195. https://doi.org/10.1007/s00191-023-00830-w

Lucas, R. E. (1967). Adjustment costs and the theory of supply. *Journal of Political Economy, 75*(4), 321–334.

Mansfield, E. (1961). Technical change and the rate of imitation. *Econometrica, 29*(4), 741–766.

Mantegna, R. N., & Stanley, H. E. (1995). Scaling behaviour in the dynamics of an economic index. *Nature, 376*, 46–49.

Mantegna, R. N., & Stanley, H. E. (2000). *An Introduction to Econophysics: Correlations and Complexity in Finance*. Cambridge University Press.

Mattsson, L.-G., & Weibull, J. W. (2002). Probabilistic choice and procedurally bounded rationality. *Games and Economic Behavior, 41*(1), 61–78. https://doi.org/10.1016/S0899-8256(02)00014-3

McFadden, D. (1974). Conditional logit analysis of qualitative choice behavior. In P. Zarembka (Ed.), *Frontiers in Econometrics* (pp. 105–142). Academic Press.

Pazy, A. (1983). *Semigroups of Linear Operators and Applications to Partial Differential Equations*. Springer.

Prince, G. K. K., Tabassum, S., & Jahan, M. K. (2026). *Mapping the Automation Frontier: A Task-Level Cost-Substitution Framework for Bangladesh's Ready-Made Garment Industry* (January 1, 2026). SSRN Working Paper No. 7765579. https://ssrn.com/abstract=7765579 or http://dx.doi.org/10.2139/ssrn.7765579

Prince, G. K. K., Tabassum, S., & Jahan, M. K. (2026). *scs-model: Replication Package for Mapping the Automation Frontier in Bangladesh's RMG Industry* (Version 0.1.0) [Computer software]. https://github.com/The-Studio-of-Sadiq/SCS-Model

Shahshahani, S. (1979). *A New Mathematical Framework for the Study of Linkage and Selection*. Memoirs of the American Mathematical Society, 17(211).

# Appendix A. Proofs and Derivations

**A.1 Proposition 1.** Take $\mathcal L=\tfrac m2w(\theta)\theta_t^2-\tfrac D2w^*\lvert\nabla\varphi\rvert^2-V(A(\theta))$ and $\mathcal R=\tfrac\mu2w\theta_t^2$, with $w'(\theta)=A(1-A)(1-2A)$ and $dV/d\theta=s(\theta-\theta^*)w$. Then:

- $\partial\mathcal L/\partial\theta_t=mw\theta_t$, so $\tfrac{d}{dt}(mw\theta_t)=mw\theta_{tt}+mw'\theta_t^2$.
- $\partial\mathcal L/\partial\theta=\tfrac m2w'\theta_t^2-s(\theta-\theta^*)w$, plus the spatial term $\nabla\cdot(Dw^*\nabla\varphi)$ after integration by parts, with the natural condition $\partial_\nu\varphi=0$.

The Euler–Lagrange–Rayleigh equation $\tfrac{d}{dt}\partial_{\theta_t}\mathcal L-\partial_\theta\mathcal L=-\partial_{\theta_t}\mathcal R$ gives

$$mw\theta_{tt}+\tfrac m2w'\theta_t^2+\mu w\theta_t+s(\theta-\theta^*)w-\nabla\cdot(Dw^*\nabla\varphi)=0.$$

Dividing by $w$ and using $w'/w=1-2A$ yields (6).

- *Overdamped case.* Setting $m=0$ with uniform $\varphi$ gives (7). Then $A_t=w\theta_t=-wV'(A)/\mu$, because $V'(A)=s(\theta-\theta^*)$.
- *LQ form.* Expanding (6) to first order in $\varphi$ and $\theta_t$, the velocity-squared term drops. With $w\approx w^*$, the spatial term is $D\nabla^2\varphi+D\nabla\ln w^*\cdot\nabla\varphi$, which gives (8).
- *Forcing.* Since dissipation acts on the absolute rate $\theta_t=\varphi_t+\theta^*_t$, a moving target generates the forcing $-\mu\theta^*_t$. ∎

**A.2 Theorem 2.** (a) Equation (7) is linear with solution $\theta(t)=\theta^*+[\theta(0)-\theta^*]e^{-t/\tau}$, which stays finite, so $A\in(0,1)$.

(b) Multiply the undivided equation in A.1 by $\theta_t$ and integrate. With frozen costs and Neumann conditions, $\tfrac{d}{dt}\int[\tfrac m2w\theta_t^2+\tfrac D2w^*\lvert\nabla\varphi\rvert^2+V]\,dx=-\mu\int w\theta_t^2\,dx$. Local exponential stability follows from the linearisation, which is the LQ system.

The inertial free-energy dynamics can reach the boundary in finite time. In $A$-coordinates, the uniform equation is $mA_{tt}+\mu A_t+V'(A)+\tfrac m2\tfrac{2A-1}{A(1-A)}A_t^2=0$. Near $A=0$ this admits asymptotic solutions $A\sim C(T-t)^2$. Global convergence therefore needs an additional interior hypothesis.

(c) The LQ system is a linear damped wave equation with a positive zeroth-order term. Well-posedness follows from semigroup theory (Pazy, 1983; Evans, 2010). Each modal polynomial $m\lambda^2+\mu\lambda+q$ with $q\ge s>0$ has roots with real part at most $\max\{-\mu/(2m),\,(-\mu+\sqrt{\max(\mu^2-4ms,0)})/(2m)\}<0$, uniformly in the mode. ∎

**A.3 Theorem 3.** For linear $\psi$, $\theta^*_h=(\psi(t+h/2)-R)/s$ and $\theta^*_{h,t}=g/s$.

- In (7), a constant offset solves $0=g/s+(\varphi_p)/\tau$, so $\varphi_p=-g\tau/s$.
- In (8), $s\varphi_p=-\mu g/s$ gives the same offset.

Hence $\theta_p=(\psi(t+h/2)-g\tau-R)/s=(\psi(t+\ell)-R)/s$, and deviations decay by Theorem 2. For the inertial free-energy model, the constant-velocity solution has $\theta_t=g/s$, and the omitted term contributes the implicit offset $-(m/2s)(1-2A)(g/s)^2$, of order $m(g/s)^2/s$. ∎

**A.4 Crossing times.** With $\psi(t)=-0.0969+0.074(t-2026.92)$, $\hat h=3.65$ and $\tau=1$, (12) gives $t_i^*=2026.92+(R_i+0.0969)/0.074-0.83$. For laser washing this is 2031.2, and for AI vision QC 2038.1. Both match the numerical solution.

# Appendix B. Numerical Methods and Reproducibility

**Calibration and projections.** Uniform-mode equations were integrated with `scipy.integrate.solve_ivp` (LSODA, maximum step 0.01 years). Integration was split at every discontinuity of $\psi$ and every kink of $\psi_h$, and $\psi_h$ was computed analytically (checked against quadrature to $6\times10^{-12}$). Calibration used `scipy.optimize.least_squares` on logit residuals, with $s\in[0.05,5]$ and $h\in[0,7]$.

**Robustness.** The pairs bootstrap (Efron and Tibshirani, 1993) used 1,000 resamples of the 12 tasks (seed 202606), all of which converged. Leave-one-task-out refits were run for every model in Table 6. The workforce weights were perturbed with a Dirichlet distribution with $\alpha_i=300\,w_i$ (2,000 draws, seed 202607). The exact free-energy equation (6) was integrated alongside the LQ equation (8) for $\zeta\in\{0.5,1\}$.

**Spillover simulation.** The spillover PDE was solved on a $101\times101$ grid over $(x_2,x_3)\in[0,10]^2$ at $x_1=8$, with mirror-ghost Neumann boundaries and an explicit damped leapfrog scheme ($\Delta x=0.1$, $\Delta t=0.025$ years, within the CFL limit). The parameters satisfy $D=m$, so that $c=(D/m)^{1/2}=1$, and the screening length is $\lambda=(D/s)^{1/2}$.

**Independent checks.** The headline numbers were recomputed independently. A static logit regression of $\operatorname{logit}(A_{\text{obs}})$ on $R_i$ reproduces $\hat s=0.5346$, the effective offset $-0.169$ and $R^2=0.804$, and the closed-form crossing times match the numerical ones.

# Appendix C. Why the Conservative Four-Field Formulation Was Abandoned

An earlier draft of this paper used four independent fields $(H,L,A,K)$, with Lagrangian $\mathcal L=\tfrac12(H_t^2+L_t^2+A_t^2+K_t^2)-\tfrac{c_H}{2}\lvert\nabla H\rvert^2-V$ and bilinear potential $V=\omega L+rK+c_AA-\alpha HA-\beta HK+\gamma HL$. Its Euler–Lagrange equations are correct, but the model has four defects:

1. **No consistent equilibrium.** Stationarity requires $H=-\omega/\gamma=c_A/\alpha=r/\beta$ at the same time. These are compatibility conditions on the parameters, not alternative equilibria. Generically, no equilibrium exists.
2. **No minimum.** $V$ is linear in $L$, $A$ and $K$, so it is unbounded below. Its Hessian has a zero diagonal and nonzero off-diagonal entries, so it is indefinite: stationary points are saddles.
3. **Instability.** Linearisation gives $\Omega^4=\alpha^2+\beta^2+\gamma^2$, not $\alpha^2+\beta^2-\gamma^2$ as the draft stated. This always yields an exponentially growing mode.
4. **No convergence.** Without dissipation the system conserves energy, so its trajectories cannot settle at a cost-minimising configuration.

The present formulation keeps the draft's central ideas (task space, economically interpreted fields, a least-action principle, wave-like propagation and an RMG calibration). It replaces the bilinear conservative system with the convex SCS free energy, written in the Fisher–Shahshahani metric and with Rayleigh dissipation.
