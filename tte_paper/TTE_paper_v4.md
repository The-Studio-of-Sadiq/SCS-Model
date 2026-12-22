---
title: "The Task-Technology Equilibrium (TTE) Model: A Dissipative Field Framework for Automation Dynamics over Task Space, with an Illustration from Bangladesh's Ready-Made Garment Industry"
---

**Golam Kuadir Khan Prince**

Department of Electrical and Electronic Engineering, Hajee Mohammad Danesh Science and Technology University, Dinajpur-5200, Bangladesh

Corresponding author: golamkuadirkhanprince@gmail.com

Working paper, version 4, December 2026

# Abstract

Task-based theories of automation explain *which* tasks machines take over, but they say little about *when* this happens or *how fast*. This paper develops the Task-Technology Equilibrium (TTE) model, a dynamic framework for any sector whose task-level automation and labour costs can be written as log-linear functions of task attributes. TTE generalises the Static Cost Substitution (SCS) model of Prince, Tabassum and Jahan (2026), which derives a static automation frontier as a hyperplane in a task space of intensity, complexity and skill.

TTE treats the automation share of each task as a single primary field over task space, with labour, capital and an economic-health index as derived fields. Its dynamics follow from a Principle of Least Economic Action with dissipation. The potential is the bounded-rationality free energy of the cost comparison. The inertia and friction terms use the natural (Fisher–Shahshahani) metric on shares. Spillovers between neighbouring tasks add a gradient term.

We show that the resulting free-energy dynamics reduce *exactly* to a linear relaxation of the log-odds of automation when inertia is negligible. This yields the logistic diffusion law, with a target set by costs. With inertia, the dynamics equal a damped linear Klein–Gordon equation plus a quadratic velocity correction, which is negligible numerically (at most 0.004 in adoption share for the wage step studied here).

We prove six results:

1. The stationary state is the logit form of the SCS rule, and it collapses to the SCS hyperplane as noise vanishes.
2. The dynamics dissipate energy, converge globally in the overdamped case, and are locally exponentially stable with inertia.
3. Under trending costs, the realised adoption front is the SCS hyperplane shifted in time by a closed-form lead or lag.
4. Automation timing rises with complexity and skill and, with the SCS slopes, falls with intensity.
5. Adjustment overshoots locally if and only if $\mu^2<4ms$.
6. Localised shocks propagate at the finite speed $c=(D/m)^{1/2}$, with screening length $(D/s)^{1/2}$.

We illustrate the model with Bangladesh's ready-made garment (RMG) industry, using only published adoption figures. They are few: three tasks from a vendor's page and four production stages from a World Bank survey. They do not identify the model. In every fit, the 95% interval for the effect of the cost index on adoption includes zero, and one reading of the World Bank data gives the wrong sign. The data cannot show whether firms adopt ahead of the cost frontier or behind it. They do allow a conditional calculation. Starting from published adoption, and other things equal, the proposed rise in the entry wage from BDT 12,500 to 17,000 would raise the adoption of automated cutting from 32% to between 39% and 46% in the long run. RFID tracking would rise from 26% to 32–39%, and AI inspection from 12% to 15–20%.

An earlier version reported crossing years, volumes of automated work and a forward shift of adoption. Those results rested on the SCS authors' own estimates of adoption and employment, which have been withdrawn, so they are withdrawn here too. The contribution of this paper is the theory, a set of falsifiable predictions, and a statement of the data needed to test them.

**Keywords:** task-based automation; automation frontier; field theory; least action; Rayleigh dissipation; Fisher metric; technology diffusion; adjustment costs; bounded rationality; labour displacement; ready-made garments; Bangladesh

**JEL codes:** J23, J24, O33, O14, C61, L67

# 1. Introduction

How technological change redistributes work across tasks is one of the central questions of contemporary economics. Two frameworks dominate. The routine-biased technical change literature (Autor, Levy and Murnane, 2003; Autor and Dorn, 2013; Goos, Manning and Salomons, 2014) and the task-based model of Acemoglu and Restrepo (2018, 2019) both explain which tasks are exposed to automation by comparing, task by task, the costs or comparative advantages of machines and workers. Both are essentially static. They locate the boundary between automated and manual tasks at a point in time. They do not describe the path the economy takes when that boundary moves, how quickly adoption responds to a change in costs, or how a breakthrough in one task affects neighbouring tasks.

The Static Cost Substitution (SCS) model (Prince, Tabassum and Jahan, 2026) applies the task-based logic to a developing-country manufacturing sector, Bangladesh's ready-made garment (RMG) industry:

- It places each production task at a point of a task space $\Omega=[0,10]^3$ (intensity, complexity, skill).
- It specifies exponential task-level cost schedules that include developing-country frictions: import duties, captive diesel backup, infrastructure upgrades and training.
- It shows that the automation frontier is a hyperplane, whose normal vector and time-varying offset follow from the cost parameters. The task scores and cost slopes are declared assumptions, not estimates.

SCS is a static cost comparison and treats time through comparative statics. This paper adds dynamics.

The Task-Technology Equilibrium (TTE) model describes an economy as a field rather than as independent static problems: a continuously evolving distribution of automation over the space of tasks. We write an action functional over task space and time, derive the governing equations by the calculus of variations, and state precisely which results are exact, which are local, and which are approximations. The theory is general. It applies to any sector in which task-level automation and labour costs are log-linear in task attributes. Bangladesh's RMG sector is an illustration, not the limit of its applicability.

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
6. An illustration from a developing-country manufacturing sector.

**Results.** Using the Fisher–Shahshahani metric for inertia and friction makes the free-energy dynamics reduce exactly to a linear log-odds relaxation in the overdamped limit (Proposition 1). The model used in the illustration is therefore the exact free-energy model, not an approximation of it. With inertia, the dynamics are the linear-quadratic model plus a velocity-squared correction. We bound that correction both analytically and numerically. Six theorems follow, covering static limit, stability, frontier timing, heterogeneity, overshooting and propagation.

The illustration gives a negative result. Published adoption figures cover too few tasks to identify the model's parameters or to compare it with simpler models. We therefore make no claim that TTE fits adoption data, and we give no dates by which tasks will be automated. What published data do support is a conditional calculation of how adoption would respond to the proposed 2026 wage, starting from observed levels (Section 6).

**Outline.** Section 2 positions TTE in the literature. Section 3 develops the model in general form. Section 4 states and proves the main results. Section 5 sets out the published data and what they identify. Section 6 reports conditional responses for the Bangladesh RMG sector and illustrative simulations, Section 7 lists falsifiable predictions, Section 8 discusses policy, limitations and extensions, and Section 9 concludes. Appendix A collects proofs, Appendix B describes the numerical methods, and Appendix C explains why an earlier conservative four-field formulation was abandoned.

# 2. Related Literature and Positioning

**Task-based models and polarisation.** Autor, Levy and Murnane (2003) classify tasks by routine content and show that computerisation substitutes for codifiable tasks. Acemoglu and Autor (2011) formalise the assignment of tasks to skills and capital. Acemoglu and Restrepo (2018, 2019, 2020) separate displacement from reinstatement effects and estimate the employment effects of robots. Goos, Manning and Salomons (2014) and Autor and Dorn (2013) document job polarisation. These models are static or comparative-static.

**Dynamic and spatial task-space models.** Hodge (2025) defines an $n$-dimensional task space with time-varying "viable" and "automatable" subsets. This gives a conceptual micro-foundation for displacement and reinstatement in which nearby tasks are affected similarly, but it offers no formal results or estimation. Charalampidis (2024) embeds task-based automation in New Keynesian models and studies how nominal and real frictions shape the transition to a permanent automation shock. He finds that price rigidities increase labour displacement and reduce transitional gains.

Diffusion equations have been used for technology adoption across space. Comin, Dmitriev and Rossi-Hansberg (2012) estimate that diffusion slows with distance from adoption leaders. Knez (2023) adapts a diffusion equation to a space of implementation costs proxied by relative wages, and explains uneven development across countries.

TTE shares the task-space representation with Hodge (2025), dynamics and frictions with Charalampidis (2024), and the diffusion structure with Comin, Dmitriev and Rossi-Hansberg (2012) and Knez (2023). It differs from them in three ways:

1. Its diffusion acts over *task attributes* within a sector, not over geography or countries.
2. Its equation is second-order (telegraph-type) rather than first-order, so spillovers travel at a finite speed.
3. Its potential is derived from a sector-specific cost frontier.

**Technology diffusion.** The S-shaped diffusion of new technologies is classic (Griliches, 1957; Mansfield, 1961; Bass, 1969; Geroski, 2000), and adoption lags are long and heterogeneous (Comin and Hobijn, 2010). In logistic models, adoption speed is proportional to adopters times non-adopters. The overdamped free-energy TTE equals such a law exactly, with its target set by costs (Proposition 1). Comparing TTE with a Mansfield–Griliches specification needs adoption data over time, which are not published for this sector.

**Adjustment costs, investment and metric dynamics.** Convex adjustment costs make factor demand sluggish (Lucas, 1967; Gould, 1968; Hamermesh and Pfann, 1996; Hall, 2004). Irreversibility and uncertainty create option values (Abel and Eberly, 1994; Dixit and Pindyck, 1994). Measuring adjustment costs in the Fisher–Shahshahani metric is standard in evolutionary dynamics, where it turns the replicator equation into a gradient flow (Shahshahani, 1979; Hofbauer and Sigmund, 1998). We use the same metric for automation shares.

**Discrete choice and bounded rationality.** The logit rule arises from random-utility maximisation (McFadden, 1974). Equivalently, it arises from minimising expected cost minus an entropy term (Anderson, de Palma and Thisse, 1992; Mattsson and Weibull, 2002). SCS uses a normal-noise (probit) rule, which is numerically close to the logit after rescaling (Amemiya, 1981).

**Econophysics.** Mantegna and Stanley (1995, 2000) and Kleinert (2009) brought statistical-physics tools into finance, and Farmer and Foley (2009) argued for richer dynamical models of the economy. TTE applies variational field methods to production. Its Lagrangian is built from an economically interpreted cost structure.

**Bangladesh RMG automation.** Institutional studies document employment losses from technological upgrading (BLF, BRAC University and Solidaridad, 2025), a declining female share of the workforce (BRAC University, ETI Bangladesh and GIZ, 2023), and the risk of large female job losses by 2041 (CPD, 2026). SCS (Prince, Tabassum and Jahan, 2026) derives a task-level cost frontier for the sector and compares it with published crew sizes. The World Bank's technology adoption survey (Gu, Nayyar and Sharma, 2021) is the only official source on adoption by production stage that we found.

**Table 1. Positioning of TTE relative to closely related frameworks.**

| Framework | State space | Dynamics | Adoption timing | Spillovers | Calibration |
|---|---|---|---|---|---|
| Autor, Levy and Murnane (2003) | Occupations | Static | No | No | US occupational data |
| Acemoglu and Restrepo (2018, 2019) | Task continuum | Comparative static | No | No | Theory / US data |
| Hodge (2025) | $n$-dimensional task space | Moving subset boundaries (conceptual) | Not derived | Similar tasks affected similarly | None |
| Charalampidis (2024) | Task-based NK economy | Dynamic general equilibrium with frictions | Aggregate transition path | No | Theory / simulation |
| Comin, Dmitriev and Rossi-Hansberg (2012); Knez (2023) | Geographic or cost space | Diffusion (first-order) | Yes | Yes (distance decay) | Cross-country |
| SCS (Prince, Tabassum and Jahan, 2026) | Task space $\Omega\subset\mathbb{R}^3$ | Static (comparative statics in $t$) | Conditions only | No | Bangladesh RMG (assumed cost slopes) |
| **TTE (this paper)** | **Field over $\Omega\times\mathbb{R}_{\ge0}$** | **Second-order dissipative (variational)** | **Closed form** | **Finite speed $(D/m)^{1/2}$** | **Bangladesh RMG (illustration)** |

# 3. The TTE Model

## 3.1 Task space and cost primitives (general form)

Production is decomposed into tasks. A task is a point $x=(x_1,x_2,x_3)$ of a compact task space $\Omega\subset\mathbb{R}^3$, where $x_1$ is intensity, $x_2$ complexity and $x_3$ skill requirement. The theory works for any finite number of attributes. Per-hour costs of automated and manual execution are log-linear in task attributes:

$$c_A(x,t)=\bar c_A(t)\,e^{\phi x_1+\delta_1x_2+\delta_2x_3},\qquad c_L(x,t)=\bar c_L(t)\,e^{\eta_0x_1+\eta_1x_2+\eta_2x_3}.\qquad (1)$$

The log cost advantage of automation is then

$$\Delta(x,t)\equiv\ln\frac{c_L}{c_A}=\psi(t)-R(x),\qquad R(x)=n\cdot x,\qquad \psi(t)=\ln\frac{\bar c_L(t)}{\bar c_A(t)},\qquad (2)$$

where $n=(\phi-\eta_0,\ \delta_1-\eta_1,\ \delta_2-\eta_2)$ is the normal vector of the automation frontier and $\psi(t)$ is its offset. The SCS decision rule is $D(x,t)=\mathbf{1}[R(x)<\psi(t)]$. Under the routine-biased conditions $\delta_1>\eta_1$ and $\delta_2>\eta_2$, complexity and skill protect tasks.

For the Bangladesh RMG illustration (Section 5), the SCS calibration gives $n=(-0.1395,\,0.1768,\,0.1176)$. For a task whose machine replaces a crew of 10.5 workers, $\psi=-0.4044$ under the 2023 minimum wage and $-0.0969$ under the proposed 2026 wage. If one machine replaces $M$ workers at equal output, $\psi$ changes by $\ln(M/10.5)$. The frontier is a single hyperplane only when $M$ is the same for all tasks; otherwise $R(x)$ is replaced by $R(x)-\ln(M(x)/10.5)$. SCS gives no trend for $\psi$ after 2026, and we assume none.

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

$$m\,\varphi_{tt}+\mu\,\varphi_t-D\,\nabla^2\varphi+s\,\varphi=-m\,\theta^*_{tt}-\mu\,\theta^*_t+D\,(\nabla\ln w^*)\cdot\nabla\varphi.\qquad (8)$$

With linear $\psi(t)=\psi_0+gt$, the right-hand side is the constant $-\mu g/s$, plus a drift term that vanishes where $w^*$ is constant.

*Proof.* See Appendix A.1. ∎

Proposition 1 resolves the relation between the free energy and the dynamics. Section 6 uses the overdamped, spatially uniform case, which is the *exact* free-energy model (7). The LQ equation (8) is the linearisation used for inertia and spillovers. Along the moving solution, the omitted term has magnitude at most $\tfrac m2(g/s)^2$. If the log-odds target moves by $g/s=0.1$ a year, this is at most $0.005\,m$. For the proposed 2026 wage step, the free-energy and LQ adoption paths differ by at most 0.004 in adoption share across the working range of $s$, even with damping as low as $\zeta=0.5$ (Section 6.3).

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

**Table 3. TTE parameters (general) and the values used in the RMG illustration.**

| Symbol | Meaning | Units | RMG illustration |
|---|---|---|---|
| $n$ | Frontier normal vector | log cost per task unit | $(-0.1395,0.1768,0.1176)$, SCS Table 5; assumed |
| $\psi$ | Frontier offset for a crew of 10.5 | log cost | $-0.8507$ (2018 wage), $-0.4044$ (2023 wage), $-0.0969$ (proposed 2026 wage) |
| $s$ | Bounded rationality | log cost | 0.51 to 1.07, from published adoption; very imprecise |
| $h$ | Planning horizon | years | not identified; not used |
| $\tau=\mu/s$ | Adoption time constant | years | assumed 1.0 (range 0.5–2.0) |
| $\zeta$ | Damping ratio | — | overdamped; 0.5–2 in illustrations |
| $c=(D/m)^{1/2}$ | Spillover signal speed | task units/yr | illustrative 1.0 |

The offsets follow the statutory entry wage: BDT 8,000 from December 2018 (Dhaka Tribune, 2018), 12,500 from December 2023 (Bangladesh Minimum Wage Board, 2023) and 17,000 in the draft recommendation of December 2026 (The Financial Express, 2026). The last had not been finalised when this version was written. Following SCS, a wage change shifts $\psi$ by the log of the wage ratio, so the proposed step is $\ln(17{,}000/12{,}500)=0.3075$. This holds machine prices and the exchange rate fixed. SCS applies the rule to 2023 and 2026 only. We extend it to 2018, where the assumption is stronger because the taka has since depreciated.

# 4. Theoretical Results

Each result states whether it is exact for the free-energy model, local, or a property of the LQ approximation. Proofs are in Appendix A.

**Three distinct claims.** We separate (i) *mathematical* properties of the dynamical system (existence, stability, convergence), (ii) the *economic interpretation* of its equilibrium (the bounded-rationality cost-minimising allocation of SCS), and (iii) *empirical* evidence that firms follow these dynamics. Theorems 1–6 establish (i) and connect it to (ii). They do not establish (iii). Convergence of the equations to the SCS allocation does not show that actual firms converge to an optimal allocation. That is an empirical question, and Section 5 shows that published data cannot yet answer it.

**Theorem 1 (static limit; exact).** With frozen costs, the unique equilibrium of (6) is $\theta=\theta^*$, that is,

$$A_\infty(x)=\Lambda\!\Big(\frac{\psi-R(x)}{s}\Big).\qquad (10)$$

As $s\to0^+$, $A_\infty\to\mathbf 1[R(x)<\psi]$ away from the hyperplane, and $A_\infty=\tfrac12$ on $R(x)=\psi$. This is the SCS decision rule and frontier. For finite $s$, (10) is the logit counterpart of the SCS probit rule, with $s\approx\sigma/1.7$ under the usual scaling (Amemiya, 1981).

*Proof.* At an equilibrium, $\theta_t=0$. Multiply the stationary form of (6) by $w\varphi$ and integrate. With $\partial_\nu\varphi=0$ this gives $D\int w^*\lvert\nabla\varphi\rvert^2+s\int w\varphi^2=0$, hence $\varphi\equiv0$. The limit follows from $\Lambda(z/s)\to\mathbf 1[z>0]$ for $z\ne0$. ∎

**Theorem 2 (dissipation and stability).** Let costs be frozen and $m,\mu,s>0$, $D\ge0$.

(a) *Exact, overdamped.* For the spatially uniform free-energy dynamics (7), every solution converges exponentially to $\theta^*$ at rate $1/\tau$, and $A$ remains in $(0,1)$.

(b) *Exact, inertial: energy identity.* For smooth solutions of (6) that remain in $(0,1)$, the energy $E=\int[\tfrac m2w\theta_t^2+\tfrac D2w^*\lvert\nabla\varphi\rvert^2+V]\,dx$ satisfies $dE/dt=-\mu\int w\theta_t^2\,dx\le0$. The equilibrium is locally exponentially stable. Global convergence in the inertial case requires the trajectory to stay in the interior. This is not automatic: with enough kinetic energy the share can reach 0 or 1 in finite time. We therefore do not claim it.

(c) *LQ model.* For initial data in $H^1(\Omega)\times L^2(\Omega)$, the homogeneous LQ equation (8) with constant $w^*$ and Neumann conditions has a unique global solution. Its energy $\int[\tfrac m2\varphi_t^2+\tfrac D2\lvert\nabla\varphi\rvert^2+\tfrac s2\varphi^2]$ decays exponentially. Each Neumann eigenmode, with eigenvalue $\kappa\ge0$, solves $m\lambda^2+\mu\lambda+s+D\kappa=0$, whose roots have negative real parts.

*Remark (time-varying costs).* When $\theta^*$ moves, the forcing does work on the system, and energy need not decrease monotonically. The relevant attractor is the moving solution of Theorem 3.

**Theorem 3 (moving frontier and closed-form lead or lag).** Let $\psi(t)=\psi_0+g(t-t_0)$ with $g>0$ and horizon $h\ge0$. For the overdamped free-energy model (exactly) and for the LQ model (exactly), the attracting solution is

$$\theta_p(x,t)=\frac{\psi(t+\ell)-R(x)}{s},\qquad \ell=\frac h2-\tau,\qquad (11)$$

and all solutions converge to it exponentially. Its adoption front $\{A=\tfrac12\}$ is the hyperplane $R(x)=\psi(t+\ell)$. The front moves along $n/\lVert n\rVert$ at speed $v=g/\lVert n\rVert$, and task $x$ crosses majority automation at

$$t^*(x)=t_0+\frac{R(x)-\psi_0}{g}-\ell.\qquad (12)$$

For the inertial free-energy model, (11) holds up to a correction of order $m(g/s)^2/s$ in $\theta$, which is small when costs move slowly relative to $s$. Equation (12) describes the attracting solution. A particular trajectory differs from it by an exponentially decaying transient. In the RMG illustration, $\lVert n\rVert=0.2541$, so the front moves 3.9 task units for each log point of $\psi$.

**Theorem 4 (heterogeneous timing; permanent labour zone).** Along the attracting solution, $\partial t^*/\partial x_j=n_j/g$. Under the routine-biased conditions $\delta_1>\eta_1$ and $\delta_2>\eta_2$, timing rises with complexity and skill. If also $\phi<\eta_0$, as in the SCS calibration, it falls with intensity. These effects hold crew size fixed. With the SCS slopes, one unit of skill delays a task 0.67 times as long as one unit of complexity, and one unit of intensity advances it 0.79 times as long. These ratios do not depend on $g$. If $\psi(t)$ rises only to a finite limit $\psi_\infty$, tasks with $R(x)>\psi_\infty$ never reach majority automation.

*Remark.* Strictly rising labour costs and falling automation costs do not by themselves guarantee a crossing, because the cost gap may shrink towards a positive limit. A crossing requires the cost ratio to exceed $e^{R(x)}$ at some finite time, as in Assumption (A) of SCS. Because intensity enters with a negative sign, displacement in this task space follows a gradient rather than strict polarisation.

**Theorem 5 (local oscillation criterion).** Linearising (6) around equilibrium ($\theta=\theta^*$, $\theta_t=0$) gives exactly the LQ equation, because the velocity-squared term is second order. Hence mode $\kappa$ is locally underdamped if and only if $\mu^2<4m(s+D\kappa)$. For a small uniform step in the cost ratio, $\theta$ overshoots if and only if $\zeta<1$, by the fraction $\exp(-\pi\zeta/\sqrt{1-\zeta^2})$. This criterion is local. For finite steps, the nonlinear free-energy response differs slightly: 16.2% overshoot in $A$, against 16.0% in the LQ model, for $\zeta=0.5$ and the proposed 2026 wage step (Section 6.3).

**Theorem 6 (finite-speed propagation; LQ).** For $m,D>0$, the principal part of (8) is $m\partial_t^2-D\nabla^2$, so disturbances propagate with finite speed

$$c=(D/m)^{1/2}.\qquad (13)$$

A localised change in $\theta^*$ supported in $B_r(x_0)$ cannot affect tasks outside $B_{r+ct}(x_0)$ at time $t$ (Courant and Hilbert, 1962; Evans, 2010). Damping and the $s\varphi$ term attenuate disturbances without changing $c$. In steady state, the response of $-D\nabla^2\varphi+s\varphi=$ (source) to a localised source decays over the screening length

$$\lambda=(D/s)^{1/2}.\qquad (14)$$

As $m\to0$, propagation becomes instantaneous but exponentially weak at distance. The second-order (telegraph) structure, inherited from investment-pipeline inertia, is what makes spillover delays proportional to task-space distance a testable prediction.

# 5. Illustration: Published Adoption Data for Bangladesh RMG

## 5.1 Data

We use only published adoption figures. An earlier version of this paper fitted the model to adoption rates for 12 tasks taken from the SCS replication package. Those rates were the SCS authors' own estimates, and the revised SCS paper withdraws them, together with its estimates of employment and female shares by task. No published source gives adoption for all 12 tasks. Two sources give part of the picture:

- **iFactory (2026)** gives current adoption of automated cutting, RFID or barcode tracking and AI inspection. This is a vendor's page. It attributes the figures to a survey of 650 factories in 2025–26 by the Bangladesh Garment Manufacturers and Exporters Association, which we could not confirm.
- **The World Bank's Firm-level Adoption of Technology survey, 2019–20** (Gu, Nayyar and Sharma, 2021) gives the share of firms using more than basic technology in design, cutting, sewing and finishing. We read the shares from the bars of its Figure 2-5. For sewing, 89% of firms were beyond basic technology, but only 9% used automated machines.

**Table 4. Published adoption figures and the SCS cost index.**

| Source and date | Technology or stage | Index $R$ | Adoption |
|---|---|---|---|
| iFactory, 2025–26 | RFID or barcode tracking | −0.392 | 26% (woven 35%) |
| iFactory, 2025–26 | Automated cutting | −0.100 | 32% (woven 45%) |
| iFactory, 2025–26 | AI inspection | +0.790 | 12% (woven 15%) |
| World Bank, 2019–20 | Cutting (spreading, cutting) | −0.315 | 15% |
| World Bank, 2019–20 | Design (marker making) | −0.098 | 27% |
| World Bank, 2019–20 | Finishing (trimming, washing) | +0.101 | 7% |
| World Bank, 2019–20 | Sewing (three tasks) | +0.221 | 89% beyond basic; 9% automated |

*Notes:* The index is the mean $R$ of the SCS tasks named, as in Table 9 of the revised SCS paper. It rests on assumed task scores and cost slopes. The two sources differ in date and definition, so we do not pool them.

Neither source follows the model's order fully. In both, the group with the lowest index is not the one with the highest adoption.

## 5.2 What the data identify

We fit the static logit (10) to each source by least squares on the log-odds of adoption. Minus the reciprocal of the slope gives $s$. Minus the ratio of the intercept to the slope gives an *effective offset*, the value of $R$ at which the fitted curve crosses one half.

**Table 5. Static logit fitted to published adoption.**

| Data | Points | Slope on $R$ [95% CI] | $\hat s$ | Effective offset | Model offset, crew of 10.5 | Crew that closes the gap |
|---|---|---|---|---|---|---|
| iFactory, industry average | 3 | −0.94 [−6.95, 5.07] | 1.07 | −1.247 | −0.404 | 4.5 |
| iFactory, woven factories | 3 | −1.13 [−9.06, 6.81] | 0.89 | −0.657 | −0.404 | 8.2 |
| World Bank, automated sewing | 4 | −1.83 [−9.07, 5.41] | 0.55 | −1.067 | −0.851 | 8.5 |
| World Bank, without sewing | 3 | −1.97 [−43.68, 39.75] | 0.51 | −1.004 | −0.851 | 9.0 |
| World Bank, sewing beyond basic | 4 | +4.65 [−17.65, 26.94] | — | — | −0.851 | — |

*Notes:* Intervals use the $t$ distribution with one or two degrees of freedom. The model offset uses the wage in force at the time of each survey. The last column gives the common equal-output crew at which the model offset equals the effective offset. The third row combines two definitions, automated machines for sewing and technology beyond basic for the other stages. The fourth and fifth rows use one definition.

Three conclusions follow.

1. **The slope is too imprecise to use as an estimate.** Every interval includes zero, so the data place no upper bound on $s$. The last row has the wrong sign, because most firms had semi-automated sewing machines. We use $s$ between 0.51 and 1.07 below as a working range, which spans the four fits with the expected sign.
2. **The data do not show whether adoption leads or lags the cost frontier.** In the four rows with the expected sign, the effective offset lies below the model offset for a crew of 10.5, so adoption looks *behind* the frontier. The difference is far from significant in every row ($p\ge0.26$). A smaller crew would also have the same effect: the gap closes at common crews of 4.5 to 9.0 workers. Published headcounts in the revised SCS paper run from 4 to 15, though crews at equal output are larger where machines raise output. A lag, a smaller crew and a higher hurdle rate cannot be told apart. Crews that differ by task would also bias the fitted slope. The earlier version reported the opposite, that adoption ran ahead of the frontier. That finding came from the withdrawn estimates.
3. **The timing parameters are not identified.** One cross-section says nothing about $\tau$, $h$, $\zeta$ or $D$.

With so few points, comparing TTE with a diffusion model or an unrestricted logit would not be informative. The comparisons, bootstrap intervals and stage residuals of the earlier version are withdrawn.

![Figure 1. Published adoption and fitted static logit curves. (a) iFactory (2026). (b) World Bank survey of 2019–20 (Gu, Nayyar and Sharma, 2021), fitted with automated sewing. The curves rest on three and four points and are not statistically distinguishable from flat lines.](out_v4/fig1_adoption.png){width=6.3in}

# 6. Conditional Responses and Illustrative Dynamics

## 6.1 Response to the proposed 2026 wage

The model can be started from published adoption, so that the level is observed and only the *change* is modelled. In the overdamped case (7), a permanent shift $\delta\psi$ at time zero moves adoption from $A_0$ to

$$A(t)=\Lambda\!\Big(\ln\frac{A_0}{1-A_0}+\frac{\delta\psi}{s}\big(1-e^{-t/\tau}\big)\Big).\qquad (15)$$

Because the calculation starts from observed adoption, it does not need the crew size or the cost index of the task. It does need $s$ and $\tau$, and it assumes that adoption had settled and would otherwise have stayed at $A_0$. If adoption was still catching up with earlier wage rises, it would grow by more.

**Table 6. Modelled response of adoption to a rise in the entry wage from BDT 12,500 to 17,000.**

| Technology | Published adoption | After 1 year | Long run | Shift in $\psi$ needed to reach 50% | In wage steps |
|---|---|---|---|---|---|
| Automated cutting | 32% | 36–41% | 39–46% | 0.38–0.80 | 1.2–2.6 |
| RFID or barcode tracking | 26% | 30–34% | 32–39% | 0.53–1.11 | 1.7–3.6 |
| AI inspection | 12% | 14–17% | 15–20% | 1.01–2.12 | 3.3–6.9 |

*Notes:* Ranges run from $s=1.07$ to $s=0.51$, with $\tau=1$ year. They are scenario ranges, not confidence intervals. One wage step is 0.3075 log points. Machine prices, exchange rates and all other influences are held fixed.

In this calculation the proposed wage does not bring any of the three technologies to majority use. Automated cutting would need a shift of 1.2 to 2.6 times the proposed step. We do not turn these shifts into dates. That would need a forecast of wages and machine prices, and no source we found documents a trend in the price of garment machinery.

![Figure 2. Modelled response of adoption to the proposed wage step, starting from the iFactory averages. Lines use $s=1.07$ and $\tau=1$ year; bands cover $s$ from 0.51 to 1.07 and $\tau$ from 0.5 to 2 years.](out_v4/fig2_response.png){width=5.6in}

## 6.2 Policy shifts, employment and gender

In the model any permanent change in relative cost works like a change in the wage. Using the cost components assumed in SCS, a full exemption from duty and taxes on machinery and parts equals 35% of the proposed wage step. Replacing diesel backup with grid or battery supply equals 8%. A 10% surcharge on machine purchases offsets 19% of it. These ratios do not depend on $s$ or $\tau$, but they do depend on the assumed cost amounts.

We report no number of jobs, no volume of automated work and no breakdown by gender. Each would need employment by task, which no source we found reports. The revised SCS paper withdraws its exposure totals for the same reason. We also drop the differences by factory size and the sector-wide health index, which relied on estimated inputs.

## 6.3 Overshooting and spillover waves (illustrative)

The damping ratio $\zeta$ and the spillover speed $c$ are not identified. This subsection shows how the model behaves; it is not evidence about the industry. It uses $s=1.07$ and $\tau=1$.

**Overshooting.** For a task at $A=\tfrac12$ and the proposed wage step with $\zeta=0.5$, adoption overshoots its new equilibrium by about 16% and peaks 3.6 years after the shock. With $\zeta\ge1$ there is no overshoot. Over starting shares from 5% to 73%, the exact equation (6) and its LQ form (8) differ by at most 0.001 in adoption share for $\zeta=0.5$. At $s=0.51$ the difference is at most 0.004.

![Figure 3. Response of the automation share of a task at $A=\tfrac12$ to the proposed 2026 wage step for $\zeta\in\{0.5,1,2,\infty\}$ (LQ model, $\tau=1$, $s=1.07$).](out_v4/fig3_step.png){width=6.3in}

**Spillover waves.** Figures 4 and 5 show a persistent local push on adoption centred on the AI inspection task, such as a demonstration programme. It enters the right-hand side of (8) as a source $sB(x_2,x_3)$, where $B$ is a Gaussian of height 1 and width 1.0. This is not a change in relative cost. In (5) spillovers act on deviations from cost-justified adoption, so a permanent change in cost moves adoption to its new cost-justified level and leaves no lasting spillover. The simulation uses $\zeta=0.7$ and $c=1$ task unit per year, giving a screening length $\lambda=0.71$. Neighbouring tasks respond in order of distance in the complexity–skill plane. Each reaches half of its own steady response at:

| Task | Distance (task units) | Time to half response (years) |
|---|---|---|
| Laser washing | 2.1 | 1.1 |
| Multi-panel sewing | 2.2 | 1.2 |
| Pocket welting | 2.9 | 1.6 |
| Cutting-room tasks | 3.4–5.0 | 2.0–3.2 |

The leading edge advances at 0.83 task units per year, within the bound $c=1$.

![Figure 4. Spillover wave from a persistent local push centred on AI inspection (star), at $t=0.5$, 1, 2 and 4 years (LQ model).](out_v4/fig4_wave.png){width=6.3in}

![Figure 5. Time for the response to reach 10% of its peak steady value, with the 12 SCS tasks projected onto the complexity–skill plane. Distant tasks never reach this common threshold (">8y"), although they reach half of their own small steady response sooner, as the table shows.](out_v4/fig5_arrival.png){width=6.3in}

# 7. Falsifiable Predictions

- **P1 (ordering and spacing).** If relative costs trend upwards at rate $g>0$, tasks with equal crews reach majority automation in increasing order of $R_i$, with spacing $(R_j-R_i)/g$ years. With unequal crews the order follows $R_i-\ln M_i$, and the spacing is $[R_j-R_i+\ln(M_i/M_j)]/g$.
- **P2 (anticipation).** If firms plan ahead ($h>0$), adoption and machine imports for near-frontier tasks rise between the *announcement* and the *effective date* of a wage revision. If they do not, the response starts at the effective date. If adoption is driven instead by investment cycles, financing or buyer mandates, it will not cluster around wage announcements. The 2026 wage revision is a natural test, using customs records and factory panels.
- **P3 (gradient).** Under the same trend and with equal crews, $\partial t^*/\partial x_j=n_j/g$. With the SCS slopes, a unit of skill delays automation 0.67 times as long as a unit of complexity, and a unit of intensity advances it 0.79 times as long.
- **P4 (overshooting).** Where installation pipelines are long relative to adjustment friction ($\mu^2<4ms$), cost shocks should be followed by over-automation and partial reversal. Elsewhere, adjustment should be monotone.
- **P5 (spillover delay).** After a programme that pushes adoption in one task above its cost-justified level, adoption in neighbouring tasks rises with a delay of at least distance divided by $c=(D/m)^{1/2}$, with amplitude decaying over $(D/s)^{1/2}$. Staggered roll-outs identify $c$ and $D$.
- **P6 (size of response).** By (15), a permanent rise in the relative cost of labour of $\delta\psi$ raises the long-run log-odds of adoption by $\delta\psi/s$ in every task, other things equal. Adoption measured before the wage revision and at several later dates would therefore estimate $s$ and $\tau$ together.

# 8. Discussion

## 8.1 Policy implications

The illustration supports no targets or dates. It suggests three cautious points.

1. **Responses are gradual.** Even in the model, a 36% rise in the entry wage moves adoption by a few percentage points in the first year. Training can be planned alongside wage revisions.
2. **Announcements may matter.** If firms plan ahead, effects begin when a policy becomes credible, not when it takes effect. Prediction P2 would show whether they do.
3. **Measurement comes first.** A yearly survey of adoption, crew size and employment by task would identify $s$, $\tau$ and $h$, and would allow the gender and employment effects to be measured rather than assumed.

## 8.2 Limitations

1. **Identification.** With published data the slope is too imprecise to use, and the lead or lag, the time constant, the damping and the spillovers are not identified. The working range for $s$ comes from three and four data points.
2. **Weak sources.** The current adoption figures come from a vendor. The World Bank figures are official but date from 2019–20, cover broad stages and were read from a chart.
3. **Inherited assumptions.** The task scores, cost slopes and cost components come from SCS, where they are declared assumptions. The cost index, and so every slope in Table 5, depends on them.
4. **Partial equilibrium.** Output is constant, no new tasks appear, and wages and machine prices do not respond to automation.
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

For Bangladesh's garment industry, published adoption data are too sparse to identify the model or to test it against simpler ones. They do not show whether adoption leads or lags the cost frontier. Starting from published adoption, the proposed 2026 wage would raise the use of automated cutting from 32% to 39–46% in the long run, with smaller rises for RFID tracking and AI inspection, if nothing else changed. These figures are conditional on a working range for one parameter. The paper's contribution is a coherent, testable structure linking costs, timing and spillovers, together with a clear list of the panel data needed to test it.

# Acknowledgements

The author thanks the co-authors of the SCS study, Sadia Tabassum and Mirza Khursed Jahan, and the HSTU Research Society for discussion and encouragement, and an anonymous pre-submission reviewer for comments on version 2.

# Data and Code Availability

The adoption figures are published and are listed with their sources in `scs_paper/published_data.py`. The task scores come from the SCS replication package and are assumptions. `tte_published.py` reproduces every number, table and figure in Sections 5 and 6 and writes them to `out_v4/`. Both are in the SCS-Model repository (https://github.com/The-Studio-of-Sadiq/SCS-Model). The repository also keeps version 3 of this paper with its code. Its empirical results used the withdrawn estimates and should not be cited.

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

Bangladesh Minimum Wage Board. (2023). *Bangladesh Gazette: RMG Minimum Wage Structure 2023*. Department of Printing and Publications. https://www.dpp.gov.bd/upload_file/gazettes/51593_44441.pdf

Bass, F. M. (1969). A new product growth for model consumer durables. *Management Science, 15*(5), 215–227.

BRAC University, Ethical Trading Initiative Bangladesh, & GIZ. (2023). *Where Are the Women? A Study on the Declining Number of Women Workers in the Bangladesh RMG Industry*. https://www.ethicaltrade.org/resources/guidance-and-reports/where-are-women

Centre for Policy Dialogue (CPD). (2026). *Is Bangladesh Ready for the Future of Work? Preparing the Labour Market for Automation, AI, and Structural Transition*. Dhaka: CPD.

Charalampidis, N. (2024). Frictions and the diffusion of automation. *The Manchester School, 92*(2), 148–170. https://doi.org/10.1111/manc.12461

Comin, D., & Hobijn, B. (2010). An exploration of technology diffusion. *American Economic Review, 100*(5), 2031–2059.

Comin, D. A., Dmitriev, M., & Rossi-Hansberg, E. (2012). *The Spatial Diffusion of Technology* (NBER Working Paper No. 18534). National Bureau of Economic Research.

Courant, R., & Hilbert, D. (1962). *Methods of Mathematical Physics, Vol. II: Partial Differential Equations*. Interscience.

Dhaka Tribune. (2018, September). *Minimum wage for apparel workers set at Tk8,000*. https://www.dhakatribune.com/business/155501/minimum-wage-for-apparel-workers-set-at-tk8-000

Dixit, A. K., & Pindyck, R. S. (1994). *Investment under Uncertainty*. Princeton University Press.

Evans, L. C. (2010). *Partial Differential Equations* (2nd ed.). American Mathematical Society.

Farmer, J. D., & Foley, D. (2009). The economy needs agent-based modelling. *Nature, 460*, 685–686.

Geroski, P. A. (2000). Models of technology diffusion. *Research Policy, 29*(4–5), 603–625.

Goos, M., Manning, A., & Salomons, A. (2014). Explaining job polarization: Routine-biased technological change and offshoring. *American Economic Review, 104*(8), 2509–2526.

Gould, J. P. (1968). Adjustment costs in the theory of investment of the firm. *Review of Economic Studies, 35*(1), 47–55. https://doi.org/10.2307/2974406

Griliches, Z. (1957). Hybrid corn: An exploration in the economics of technological change. *Econometrica, 25*(4), 501–522.

Gu, Y., Nayyar, G., & Sharma, S. (2021). *Gearing Up for the Future of Manufacturing in Bangladesh*. World Bank. https://documents1.worldbank.org/curated/en/702731624306432211/pdf/Gearing-Up-for-the-Future-of-Manufacturing-in-Bangladesh.pdf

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

Prince, G. K. K., Tabassum, S., & Jahan, M. K. (2026). *Mapping the Automation Frontier: A Task-Level Cost-Substitution Framework for Bangladesh's Ready-Made Garment Industry* (revised version 2, December 2026). https://github.com/The-Studio-of-Sadiq/SCS-Model/tree/main/scs_paper. First version: SSRN Working Paper No. 7765579, https://doi.org/10.2139/ssrn.7765579

Shahshahani, S. (1979). *A New Mathematical Framework for the Study of Linkage and Selection*. Memoirs of the American Mathematical Society, 17(211).

The Financial Express. (2026, December 12). *Draft recommendations propose Tk 17,000 minimum wage for RMG workers*. https://thefinancialexpress.com.bd/trade/draft-recommendations-propose-tk-17000-minimum-wage-for-rmg-workers

# Appendix A. Proofs and Derivations

**A.1 Proposition 1.** Take $\mathcal L=\tfrac m2w(\theta)\theta_t^2-\tfrac D2w^*\lvert\nabla\varphi\rvert^2-V(A(\theta))$ and $\mathcal R=\tfrac\mu2w\theta_t^2$, with $w'(\theta)=A(1-A)(1-2A)$ and $dV/d\theta=s(\theta-\theta^*)w$. Then:

- $\partial\mathcal L/\partial\theta_t=mw\theta_t$, so $\tfrac{d}{dt}(mw\theta_t)=mw\theta_{tt}+mw'\theta_t^2$.
- $\partial\mathcal L/\partial\theta=\tfrac m2w'\theta_t^2-s(\theta-\theta^*)w$, plus the spatial term $\nabla\cdot(Dw^*\nabla\varphi)$ after integration by parts, with the natural condition $\partial_\nu\varphi=0$.

The Euler–Lagrange–Rayleigh equation $\tfrac{d}{dt}\partial_{\theta_t}\mathcal L-\partial_\theta\mathcal L=-\partial_{\theta_t}\mathcal R$ gives

$$mw\theta_{tt}+\tfrac m2w'\theta_t^2+\mu w\theta_t+s(\theta-\theta^*)w-\nabla\cdot(Dw^*\nabla\varphi)=0.$$

Dividing by $w$ and using $w'/w=1-2A$ yields (6).

- *Overdamped case.* Setting $m=0$ with uniform $\varphi$ gives (7). Then $A_t=w\theta_t=-wV'(A)/\mu$, because $V'(A)=s(\theta-\theta^*)$.
- *LQ form.* Expanding (6) to first order in $\varphi$ and $\theta_t$, the velocity-squared term drops. With $w\approx w^*$, the spatial term in (6) is $-D\nabla^2\varphi-D\,\nabla\ln w^*\cdot\nabla\varphi$, which gives (8).
- *Forcing.* Since dissipation acts on the absolute rate $\theta_t=\varphi_t+\theta^*_t$, a moving target generates the forcing $-\mu\theta^*_t$. ∎

**A.2 Theorem 2.** (a) Equation (7) is linear with solution $\theta(t)=\theta^*+[\theta(0)-\theta^*]e^{-t/\tau}$, which stays finite, so $A\in(0,1)$.

(b) Multiply the undivided equation in A.1 by $\theta_t$ and integrate. With frozen costs and Neumann conditions, $\tfrac{d}{dt}\int[\tfrac m2w\theta_t^2+\tfrac D2w^*\lvert\nabla\varphi\rvert^2+V]\,dx=-\mu\int w\theta_t^2\,dx$. Local exponential stability follows from the linearisation, which is the LQ system.

The inertial free-energy dynamics can reach the boundary in finite time. In $A$-coordinates, the uniform equation is $mA_{tt}+\mu A_t+A(1-A)V'(A)+\tfrac m2\tfrac{2A-1}{A(1-A)}A_t^2=0$. Near $A=0$ this admits asymptotic solutions $A\sim C(T-t)^2$. Global convergence therefore needs an additional interior hypothesis.

(c) The LQ system is a linear damped wave equation with a positive zeroth-order term. Well-posedness follows from semigroup theory (Pazy, 1983; Evans, 2010). Each modal polynomial $m\lambda^2+\mu\lambda+q$ with $q\ge s>0$ has roots with real part at most $\max\{-\mu/(2m),\,(-\mu+\sqrt{\max(\mu^2-4ms,0)})/(2m)\}<0$, uniformly in the mode. ∎

**A.3 Theorem 3.** For linear $\psi$, $\theta^*_h=(\psi(t+h/2)-R)/s$ and $\theta^*_{h,t}=g/s$.

- In (7), a constant offset solves $0=g/s+(\varphi_p)/\tau$, so $\varphi_p=-g\tau/s$.
- In (8), $s\varphi_p=-\mu g/s$ gives the same offset.

Hence $\theta_p=(\psi(t+h/2)-g\tau-R)/s=(\psi(t+\ell)-R)/s$, and deviations decay by Theorem 2. For the inertial free-energy model, the constant-velocity solution has $\theta_t=g/s$, and the omitted term contributes the implicit offset $-(m/2s)(1-2A)(g/s)^2$, of order $m(g/s)^2/s$. ∎

**A.4 Response to a step.** With a constant target after the step, (7) gives $\theta(t)=\theta^*+(\theta_0-\theta^*)e^{-t/\tau}$. If the system starts at rest, $\theta^*-\theta_0=\delta\psi/s$, which gives (15). The same formula holds if a permanent factor outside the model, such as a different crew or cost of capital, shifts the target by a constant that the wage step does not change. It does not hold if $\theta_0$ is still catching up with an earlier change. ∎

# Appendix B. Numerical Methods and Reproducibility

**Fits and responses.** The static logit was fitted by ordinary least squares on the log-odds of adoption. The responses in Table 6 are the closed form (15).

**Exact and LQ dynamics.** The uniform equations (6) and (8) were integrated with `scipy.integrate.solve_ivp` (relative tolerance $10^{-9}$) for the proposed wage step, from 17 starting values of $\theta$ between $-3$ and $1$ and for $\zeta\in\{0.5,1\}$.

**Spillover simulation.** The spillover PDE was solved on a $101\times101$ grid over $(x_2,x_3)\in[0,10]^2$ with mirror-ghost Neumann boundaries and an explicit damped leapfrog scheme ($\Delta x=0.1$, $\Delta t=0.025$ years, within the CFL limit). The parameters satisfy $D=m$, so that $c=(D/m)^{1/2}=1$, and the screening length is $\lambda=(D/s)^{1/2}$.

# Appendix C. Why the Conservative Four-Field Formulation Was Abandoned

An earlier draft of this paper used four independent fields $(H,L,A,K)$, with Lagrangian $\mathcal L=\tfrac12(H_t^2+L_t^2+A_t^2+K_t^2)-\tfrac{c_H}{2}\lvert\nabla H\rvert^2-V$ and bilinear potential $V=\omega L+rK+c_AA-\alpha HA-\beta HK+\gamma HL$. Its Euler–Lagrange equations are correct, but the model has four defects:

1. **No consistent equilibrium.** Stationarity requires $H=-\omega/\gamma=c_A/\alpha=r/\beta$ at the same time. These are compatibility conditions on the parameters, not alternative equilibria. Generically, no equilibrium exists.
2. **No minimum.** $V$ is linear in $L$, $A$ and $K$, so it is unbounded below. Its Hessian has a zero diagonal and nonzero off-diagonal entries, so it is indefinite: stationary points are saddles.
3. **Instability.** Linearisation gives $\Omega^4=\alpha^2+\beta^2+\gamma^2$, not $\alpha^2+\beta^2-\gamma^2$ as the draft stated. This always yields an exponentially growing mode.
4. **No convergence.** Without dissipation the system conserves energy, so its trajectories cannot settle at a cost-minimising configuration.

The present formulation keeps the draft's central ideas (task space, economically interpreted fields, a least-action principle, wave-like propagation and an application to RMG). It replaces the bilinear conservative system with the convex SCS free energy, written in the Fisher–Shahshahani metric and with Rayleigh dissipation.
