---
title: "The Task-Technology Equilibrium Model: A Dissipative Field Theory of Automation over Task Space, with an Illustration from Bangladesh's Ready-Made Garment Industry"
---

::: {custom-style="Author"}
Golam Kuadir Khan Prince
:::

::: {custom-style="Affiliation"}
Department of Electrical and Electronic Engineering, Hajee Mohammad Danesh Science and Technology University, Dinajpur 5200, Bangladesh
:::

::: {custom-style="Affiliation"}
Corresponding author. E-mail: golamkuadirkhanprince@gmail.com
:::

::: {custom-style="Affiliation"}
Working paper, version 4. December 2026
:::

::: {custom-style="Abstract Title"}
Abstract
:::

::: {custom-style="Abstract"}
Task-based theories of automation explain which tasks machines take over, but they say little about when this happens or how fast. This paper develops the Task-Technology Equilibrium (TTE) model, which adds dynamics to a static cost-substitution model of automation. The automation share of each task is treated as a field over a space of task attributes. Its evolution follows from a least-action principle with dissipation, in which the potential is the bounded-rationality free energy of the comparison between automated and manual cost. When inertia is negligible, the dynamics reduce exactly to a logistic diffusion law whose target is set by relative costs. We characterise the static limit, stability, the position and speed of the adoption front, heterogeneity in timing, overshooting, and the propagation of spillovers at finite speed. The model is illustrated with published adoption data for Bangladesh's ready-made garment industry. These data cover three technologies and four production stages, and they are too few to identify the parameters: in every fit, the 95% confidence interval for the effect of the cost index includes zero. Conditional on published adoption levels and other things equal, the proposed increase in the entry wage from BDT 12,500 to BDT 17,000 would raise the use of automated cutting from 32% to between 39% and 46% in the long run. The paper derives six testable predictions and specifies the panel data needed to assess them.
:::

::: {custom-style="Keywords"}
**Keywords:** automation; task-based models; technology diffusion; adjustment costs; bounded rationality; least-action principle; ready-made garments; Bangladesh
:::

::: {custom-style="Keywords"}
**JEL classification:** C61; J23; J24; L67; O14; O33
:::

# 1. Introduction

How technological change redistributes work across tasks is a central question in contemporary economics. Two frameworks dominate the literature. The routine-biased technical change hypothesis (Autor, Levy and Murnane, 2003; Autor and Dorn, 2013; Goos, Manning and Salomons, 2014) and the task-based model of Acemoglu and Restrepo (2018, 2019) both explain exposure to automation by comparing, task by task, the costs or comparative advantages of machines and workers. Both are essentially static. They locate the boundary between automated and manual tasks at a point in time, but they do not describe the path followed when that boundary moves, the speed at which adoption responds to a change in costs, or the effect of a breakthrough in one task on neighbouring tasks.

The Static Cost Substitution (SCS) model of Prince, Tabassum and Jahan (2026) applies the task-based approach to a manufacturing sector in a developing country, the ready-made garment (RMG) industry of Bangladesh. It places each production task at a point in a space of intensity, complexity and skill, and it specifies exponential cost schedules that include import duties, captive diesel generation, infrastructure upgrades and training. The resulting automation frontier is a hyperplane whose normal vector and offset follow from the cost parameters. SCS treats time through comparative statics only.

This paper develops the Task-Technology Equilibrium (TTE) model, which adds dynamics to that framework. The automation share is treated as a field that evolves over task space. We write an action functional for this field, derive the governing equations by the calculus of variations, and distinguish results that are exact from those that are local or approximate. The theory applies to any sector in which the costs of automated and manual execution are log-linear in task attributes. The RMG industry serves as an illustration.

The individual ingredients of the model are established. Task-space representations of automation appear in Acemoglu and Restrepo (2018) and Hodge (2025), dynamic task-based models with frictions in Charalampidis (2024), and diffusion equations over geographic or cost space in Comin, Dmitriev and Rossi-Hansberg (2012) and Knez (2023). Logistic diffusion and convex adjustment costs are classical. The contribution of this paper lies in their integration. The model combines a cost-based automation frontier with a bounded-rationality adoption equilibrium, second-order dissipative dynamics in the natural metric for shares, and spillovers that travel over task space at finite speed, and it yields the timing of the adoption front in closed form.

The theoretical analysis gives one proposition and six theorems. When inertia and friction are measured in the Fisher–Shahshahani metric, the free-energy dynamics reduce exactly to a linear relaxation of the log-odds of automation in the overdamped limit (Proposition 1). With inertia, they equal a linear-quadratic model plus a velocity-squared correction, which we bound analytically and evaluate numerically. The theorems concern the static limit, stability, the moving frontier, heterogeneous timing, overshooting and propagation.

The empirical illustration yields a negative result. Published adoption figures for the RMG industry cover too few tasks to identify the parameters of the model or to compare it with simpler alternatives. We therefore do not claim that the model fits adoption data, and we do not date the automation of any task. The published figures do support a conditional calculation of the response of adoption to the wage proposed for 2026.

The remainder of the paper is organised as follows. Section 2 reviews the related literature. Section 3 presents the model. Section 4 states the theoretical results and derives testable predictions. Section 5 describes the data and the empirical strategy. Section 6 reports the results. Section 7 discusses implications, limitations and extensions, and Section 8 concludes. Proofs are given in Appendix A, numerical methods in Appendix B, and an analysis of a conservative alternative to the model in Appendix C.

# 2. Related Literature

## 2.1 Task-based models of automation

Autor, Levy and Murnane (2003) classify tasks by routine content and show that computerisation substitutes for codifiable tasks. Acemoglu and Autor (2011) formalise the assignment of tasks to skills and capital. Acemoglu and Restrepo (2018, 2019, 2020) separate displacement from reinstatement effects and estimate the employment effects of robots. Autor and Dorn (2013) and Goos, Manning and Salomons (2014) document job polarisation. These models are static or comparative-static.

Two recent contributions introduce dynamics or an explicit task space. Hodge (2025) defines an $n$-dimensional task space with time-varying viable and automatable subsets. This provides a conceptual foundation for displacement and reinstatement in which nearby tasks are affected similarly, although it offers no formal results or estimates. Charalampidis (2024) embeds task-based automation in New Keynesian models and finds that price rigidities increase labour displacement and reduce transitional gains after a permanent automation shock.

## 2.2 Technology diffusion and adjustment costs

The S-shaped diffusion of new technologies is well documented (Griliches, 1957; Mansfield, 1961; Bass, 1969; Geroski, 2000), and adoption lags are long and heterogeneous (Comin and Hobijn, 2010). In logistic models, the speed of adoption is proportional to the product of adopters and non-adopters. Diffusion has also been studied across space. Comin, Dmitriev and Rossi-Hansberg (2012) estimate that it slows with distance from adoption leaders, and Knez (2023) applies a diffusion equation to a space of implementation costs proxied by relative wages.

Convex adjustment costs make factor demand sluggish (Lucas, 1967; Gould, 1968; Hamermesh and Pfann, 1996; Hall, 2004), while irreversibility and uncertainty create option values (Abel and Eberly, 1994; Dixit and Pindyck, 1994). In evolutionary dynamics, the Fisher–Shahshahani metric turns the replicator equation into a gradient flow (Shahshahani, 1979; Hofbauer and Sigmund, 1998). We use the same metric to measure the cost of changing automation shares.

## 2.3 Bounded rationality and field methods

The logit choice rule arises from random-utility maximisation (McFadden, 1974) and, equivalently, from the minimisation of expected cost minus an entropy term (Anderson, de Palma and Thisse, 1992; Mattsson and Weibull, 2002). SCS uses a probit rule, which is numerically close to the logit after rescaling (Amemiya, 1981). Methods from statistical physics have been applied to financial markets by Mantegna and Stanley (1995, 2000) and Kleinert (2009), and Farmer and Foley (2009) argue for richer dynamical models of the economy. The present paper applies variational field methods to production, with a Lagrangian built from an economically interpreted cost structure.

## 2.4 Automation in the garment industry of Bangladesh

Institutional studies document employment losses from technological upgrading (Bangladesh Labour Foundation, BRAC University and Solidaridad Network Asia, 2025), a declining female share of the workforce (BRAC University, Ethical Trading Initiative Bangladesh and GIZ, 2023), and a risk of large female job losses by 2041 (Centre for Policy Dialogue, 2026). Prince, Tabassum and Jahan (2026) derive a task-level cost frontier for the sector and compare it with published crew sizes. The World Bank's technology adoption survey (Gu, Nayyar and Sharma, 2021) is, to our knowledge, the only official source on adoption by production stage.

## 2.5 Position of the present model

Table 1 compares TTE with the most closely related frameworks. TTE shares its task-space representation with Hodge (2025), its treatment of dynamics and frictions with Charalampidis (2024), and its diffusion structure with Comin, Dmitriev and Rossi-Hansberg (2012) and Knez (2023). It differs from them in three respects. Diffusion acts over task attributes within a sector and not over geography or countries. The governing equation is of second order, so that spillovers travel at finite speed. The potential is derived from a sector-specific cost frontier.

::: {custom-style="Table Title"}
**Table 1.** Position of the model relative to related frameworks
:::

| Framework | State space | Dynamics | Adoption timing | Spillovers | Calibration |
|:----------|:-------|:---------|:-------|:-------|:-------|
| Autor, Levy and Murnane (2003) | Occupations | Static | No | No | US occupational data |
| Acemoglu and Restrepo (2018, 2019) | Task continuum | Comparative static | No | No | Theory / US data |
| Hodge (2025) | $n$-dimensional task space | Moving subset boundaries (conceptual) | Not derived | Similar tasks affected similarly | None |
| Charalampidis (2024) | Task-based NK economy | Dynamic general equilibrium with frictions | Aggregate transition path | No | Theory / simulation |
| Comin, Dmitriev and Rossi-Hansberg (2012); Knez (2023) | Geographic or cost space | Diffusion (first-order) | Yes | Yes (distance decay) | Cross-country |
| SCS (Prince, Tabassum and Jahan, 2026) | Task space $\Omega\subset\mathbb{R}^3$ | Static (comparative statics in $t$) | Conditions only | No | Bangladesh RMG (assumed cost slopes) |
| TTE (this paper) | Field over $\Omega\times\mathbb{R}_{\ge0}$ | Second-order dissipative (variational) | Closed form | Finite speed $(D/m)^{1/2}$ | Bangladesh RMG (illustration) |

# 3. The Model

## 3.1 Task space and costs

Production is decomposed into tasks. A task is a point $x=(x_1,x_2,x_3)$ in a compact task space $\Omega\subset\mathbb{R}^3$ with a Lipschitz boundary, where $x_1$ denotes intensity, $x_2$ complexity and $x_3$ skill requirement. The analysis extends to any finite number of attributes. The hourly costs of automated and manual execution are log-linear in task attributes:

$$\begin{aligned}c_A(x,t)&=\bar c_A(t)\,e^{\phi x_1+\delta_1x_2+\delta_2x_3},\\ c_L(x,t)&=\bar c_L(t)\,e^{\eta_0x_1+\eta_1x_2+\eta_2x_3}.\end{aligned}\qquad (1)$$

The log cost advantage of automation is then

$$\Delta(x,t)\equiv\ln\frac{c_L}{c_A}=\psi(t)-R(x),\qquad R(x)=n\cdot x,\qquad (2)$$

where $\psi(t)=\ln[\bar c_L(t)/\bar c_A(t)]$ is the offset of the automation frontier and $n=(\phi-\eta_0,\ \delta_1-\eta_1,\ \delta_2-\eta_2)$ is its normal vector. The static decision rule of SCS is $D(x,t)=\mathbf{1}[R(x)<\psi(t)]$. Under the routine-biased conditions $\delta_1>\eta_1$ and $\delta_2>\eta_2$, complexity and skill protect a task from automation.

The offset depends on the number of workers that a machine replaces. If one machine replaces $M$ workers at equal output, $\psi$ changes by $\ln(M/M_0)$ relative to its value at a reference crew $M_0$. The frontier is a single hyperplane only if $M$ is the same for all tasks. Otherwise $R(x)$ is replaced by $R(x)-\ln[M(x)/M_0]$.

## 3.2 Primary and derived fields

The automation share $A(x,t)\in(0,1)$, or equivalently its log-odds $\theta=\ln[A/(1-A)]$, is the only field with its own dynamics. Labour, capital and an index of economic health follow from it through the constitutive relations in Table 2. A formulation in which all four fields are dynamical and coupled by a bilinear potential has no stable equilibrium (Appendix C). Independent dynamics for labour or capital are left as extensions (Section 7.3).

::: {custom-style="Table Title"}
**Table 2.** Fields of the model
:::

| Field | Name | Definition | Units |
|:---|:-----|:-------------------------|:-----|
| $A(x,t)$ | Automation share | Share of the output of task $x$ executed by machines (primary field) | dimensionless |
| $L(x,t)$ | Labour density | $L=N(x)\,[1-A]$, with $N$ the labour requirement at zero automation | workers |
| $K(x,t)$ | Capital density | $K=k(x)\,A$, with $k$ the capital requirement at full automation | currency |
| $H(x,t)$ | Economic health | Unit-cost saving relative to manual execution, $H=A\,(1-e^{-\Delta})$ | share of $c_L$ |

## 3.3 Static potential

Firms observe costs with noise and do not convert whole tasks at the point of cost parity. Following the free-energy representation of logit choice (Anderson, de Palma and Thisse, 1992; Mattsson and Weibull, 2002), we define for each task

$$V(A;x,t)=-A\,\Delta(x,t)+s\,\big[A\ln A+(1-A)\ln(1-A)\big],\qquad s>0.\qquad (3)$$

The first term is the expected log unit cost relative to manual execution, where $A$ is read as a population share. The second is $-s$ times the binary entropy, and $s$ measures bounded rationality in units of log cost. Differentiation gives

$$\begin{aligned}V'(A)&=-\Delta+s\ln\frac{A}{1-A}=s\,(\theta-\theta^*),\qquad \theta^*=\frac{\psi(t)-R(x)}{s},\\ V''(A)&=\frac{s}{A(1-A)}\ge4s.\end{aligned}\qquad (4)$$

Hence $V$ is strictly convex in $A$, and its unique minimiser is the logit rule $A^*=\Lambda(\theta^*)$, where $\Lambda(z)=(1+e^{-z})^{-1}$. Since $dA/d\theta=w(\theta)\equiv A(1-A)$, the derivative with respect to the log-odds is $dV/d\theta=s(\theta-\theta^*)\,w(\theta)$. The metric introduced in Section 3.4 accounts for the factor $w$ exactly.

## 3.4 Least-action principle with dissipation

The task is the unit of economic decision, and output is produced by tasks distributed over $\Omega$. The automation field is assumed to make the following action stationary, subject to the generalised force of adjustment friction:

$$\begin{aligned}S[\theta]&=\int_0^T\!\!\int_\Omega\Big[\tfrac{m}{2}\,w(\theta)\,\theta_t^2-\tfrac{D}{2}\,w^*\lvert\nabla\varphi\rvert^2-V\big(A(\theta)\big)\Big]dx\,dt,\\ \mathcal R&=\int_\Omega\tfrac{\mu}{2}\,w(\theta)\,\theta_t^2\,dx,\end{aligned}\qquad (5)$$

with $\delta S/\delta\theta=\delta\mathcal R/\delta\theta_t$. Here $\varphi=\theta-\theta^*$ is the deviation from cost-justified adoption, and $w^*=w(\theta^*)$ is the weight evaluated at the cost-justified share.

Since $w\,\theta_t^2=A_t^2/[A(1-A)]$, the inertia and friction terms measure changes in the automation share in the Fisher–Shahshahani metric. A given change in the share is therefore relatively more costly when it is large in proportion to what remains to be converted, so that converting the first or last production lines of a task is more disruptive than converting lines in the middle of the transition.

Each term has an economic interpretation. The inertia term represents investment pipelines, such as letters of credit, shipping and commissioning, which make a rate of change persist. The gradient term represents technical knowledge, suppliers and technicians shared between neighbouring tasks. Because it acts on deviations from cost-justified adoption, it does not distort the cost-justified profile itself. The potential $V$ is the cost comparison in (3). The Rayleigh function $\mathcal R$ represents resources dissipated by hiring, dismissal, retraining and reorganisation.

Hamilton's principle requires the action to be stationary, not minimal, and the action of a dissipative system is not itself a cost. The economic content of the principle lies in the equations that it generates and in the dissipation identity of Theorem 2.

## 3.5 Governing equations

::: {custom-style="Theorem"}
**Proposition 1 (Free-energy dynamics).** Applying the Euler–Lagrange–Rayleigh operator to (5) and dividing by $w>0$ gives
:::

$$m\,\theta_{tt}+\tfrac{m}{2}(1-2A)\,\theta_t^2+\mu\,\theta_t+s\,(\theta-\theta^*)-\frac{D}{w}\nabla\!\cdot\!\big(w^*\nabla\varphi\big)=0,\qquad (6)$$

::: {custom-style="Theorem"}
with $\partial_\nu\varphi=0$ on $\partial\Omega$. (a) As $m\to0$ with a spatially uniform deviation, (6) is exactly linear in the log-odds:
:::

$$\begin{aligned}\theta_t&=-\frac{\theta-\theta^*}{\tau},\qquad \tau=\frac{\mu}{s},\\ A_t&=-\frac{A(1-A)}{\mu}V'(A)=\frac{s}{\mu}A(1-A)(\theta^*-\theta).\end{aligned}\qquad (7)$$

::: {custom-style="Theorem"}
(b) If the quadratic velocity term is neglected and the spatial term is expanded to first order in $\varphi$, (6) reduces to the forced, damped Klein–Gordon (telegraph) equation
:::

$$m\,\varphi_{tt}+\mu\,\varphi_t-D\,\nabla^2\varphi+s\,\varphi=-m\,\theta^*_{tt}-\mu\,\theta^*_t+D\,(\nabla\ln w^*)\cdot\nabla\varphi.\qquad (8)$$

Equation (7) is a logistic diffusion law in the sense of Griliches (1957) and Mansfield (1961), with a target set by the cost comparison. We refer to (8) as the linear-quadratic (LQ) form. The overdamped, spatially uniform case (7) is the exact free-energy model, and it is the case used for the conditional responses in Section 6.2. The LQ form is used for inertia and spillovers.

By the *homogeneous form* of (8) we mean the equation without the two terms in the time derivatives of $\theta^*$. The last term of (8) is a drift that vanishes when the deviation is spatially uniform.

When $\psi$ is linear in time with slope $g$, the velocity term omitted from (8) has magnitude at most $\tfrac m2(g/s)^2$ along the moving solution. For $g/s=0.1$ per year this is at most $0.005\,m$. For the wage increase studied in Section 6, the adoption paths implied by (6) and (8) differ by less than 0.005 in adoption share, for initial shares from 5% to 73%, across the working range of $s$ and even at a damping ratio of 0.5 (Appendix B).

The dynamics depend on four derived quantities: the adoption time constant $\tau=\mu/s$, the signal speed $c=(D/m)^{1/2}$, the screening length $\lambda=(D/s)^{1/2}$, and the damping ratio $\zeta=\mu/[2(ms)^{1/2}]$.

## 3.6 Planning horizon

Automation is an investment with a multi-year life. We therefore allow the target to reflect the average cost advantage over a planning horizon $h\ge0$:

$$\theta^*_h(x,t)=\frac{\psi_h(t)-R(x)}{s},\qquad \psi_h(t)=\frac1h\int_t^{t+h}\psi(u)\,du\quad(h>0),\qquad (9)$$

with $\psi_0\equiv\psi$. Under perfect foresight, $\psi_h$ incorporates announced wage revisions before they take effect. For linear $\psi$, $\psi_h(t)=\psi(t+h/2)$. The static comparison of SCS corresponds to $h=0$. Since the horizon enters only through $\theta^*$, the results below hold with $\psi$ replaced by $\psi_h$.

# 4. Theoretical Results

This section characterises the solutions of the model. Each statement indicates whether it is exact for the free-energy model, local, or a property of the LQ form. The results describe the dynamical system and relate its equilibrium to the cost-based allocation of SCS. They do not establish that firms follow these dynamics, which is an empirical question. All proofs are in Appendix A.

## 4.1 Static limit and stability

::: {custom-style="Theorem"}
**Theorem 1 (Static limit).** Let costs be constant, $s>0$ and $D\ge0$. Then the unique equilibrium of (6) is $\theta=\theta^*$, that is,
:::

$$A_\infty(x)=\Lambda\!\Big(\frac{\psi-R(x)}{s}\Big).\qquad (10)$$

::: {custom-style="Theorem"}
As $s\to0^+$, $A_\infty\to\mathbf 1[R(x)<\psi]$ away from the hyperplane $R(x)=\psi$, on which $A_\infty=\tfrac12$.
:::

The limit is the decision rule and frontier of SCS. For finite $s$, (10) is the logit counterpart of the SCS probit rule, with $s\approx\sigma/1.7$ under the usual scaling (Amemiya, 1981).

::: {custom-style="Theorem"}
**Theorem 2 (Dissipation and stability).** Let costs be constant, $m,\mu,s>0$ and $D\ge0$.
:::

::: {custom-style="Theorem Item"}
(a) Every solution of the overdamped dynamics (7) converges exponentially to $\theta^*$ at rate $1/\tau$, and $A$ remains in $(0,1)$.
:::

::: {custom-style="Theorem Item"}
(b) For smooth solutions of (6) along which $A$ remains bounded away from 0 and 1, the energy $E=\int_\Omega[\tfrac m2w\theta_t^2+\tfrac D2w^*\lvert\nabla\varphi\rvert^2+V]\,dx$ satisfies $dE/dt=-\mu\int_\Omega w\theta_t^2\,dx\le0$, and the linearisation of (6) at the equilibrium is exponentially stable.
:::

::: {custom-style="Theorem Item"}
(c) For initial data in $H^1(\Omega)\times L^2(\Omega)$, the homogeneous form of (8) with Neumann conditions has a unique global solution, whose energy decays exponentially.
:::

Part (b) does not assert global convergence. With sufficient kinetic energy the share can reach 0 or 1 in finite time, so that global convergence requires the trajectory to remain in the interior. When $\theta^*$ varies over time, the forcing does work on the system and the energy need not decrease monotonically. The relevant attractor is then the moving solution of Theorem 3.

## 4.2 The moving frontier

::: {custom-style="Theorem"}
**Theorem 3 (Moving frontier).** Let $\psi(t)=\psi_0+g(t-t_0)$ with $g>0$, and let $n\ne0$ and $h\ge0$. For the overdamped dynamics (7), and for the LQ form (8) with the drift term neglected, the attracting solution is
:::

$$\theta_p(x,t)=\frac{\psi(t+\ell)-R(x)}{s},\qquad \ell=\frac h2-\tau,\qquad (11)$$

::: {custom-style="Theorem"}
and all solutions converge to it exponentially. The adoption front $\{A=\tfrac12\}$ is the hyperplane $R(x)=\psi(t+\ell)$. It moves in the direction $n/\lVert n\rVert$ at speed $v=g/\lVert n\rVert$, and task $x$ reaches majority automation at
:::

$$t^*(x)=t_0+\frac{R(x)-\psi_0}{g}-\ell.\qquad (12)$$

The adoption front is thus the static frontier shifted in time, with a lead if $h/2>\tau$ and a lag otherwise. For the inertial free-energy model, (11) holds up to a correction of order $m(g/s)^2/s$ in $\theta$. Any particular trajectory differs from the attracting solution by an exponentially decaying transient.

::: {custom-style="Theorem"}
**Theorem 4 (Heterogeneous timing).** Along the attracting solution of Theorem 3, and for a given crew size, $\partial t^*/\partial x_j=n_j/g$. Under the routine-biased conditions, timing rises with complexity and skill. If in addition $\phi<\eta_0$, it falls with intensity. If instead $\psi(t)$ increases monotonically to a finite limit $\psi_\infty$, tasks with $R(x)>\psi_\infty$ that start below one half never reach majority automation under (7).
:::

Where crew sizes differ, $R$ is adjusted as described in Section 3.1. Rising labour costs and falling automation costs do not by themselves guarantee a crossing, because the cost gap may shrink towards a positive limit. Relative timing effects do not depend on $g$. With the slopes assumed in SCS, one unit of skill delays a task 0.67 times as long as one unit of complexity, and one unit of intensity advances it 0.79 times as long.

## 4.3 Overshooting and propagation

::: {custom-style="Theorem"}
**Theorem 5 (Local oscillation).** Let $m,\mu,s>0$ and $D\ge0$. With constant costs, the linearisation of (6) around equilibrium is the homogeneous form of (8). A Neumann mode of $-(1/w^*)\nabla\!\cdot\!(w^*\nabla)$ with eigenvalue $\kappa\ge0$ is underdamped if and only if $\mu^2<4m(s+D\kappa)$. For a small, spatially uniform step in $\theta^*$, the log-odds $\theta$ overshoots if and only if $\zeta<1$, by the fraction $\exp(-\pi\zeta/\sqrt{1-\zeta^2})$.
:::

::: {custom-style="Theorem"}
**Theorem 6 (Finite-speed propagation).** For $m,\mu,s,D>0$, disturbances governed by (8) propagate at a speed no greater than
:::

$$c=(D/m)^{1/2}.\qquad (13)$$

::: {custom-style="Theorem"}
If the system is in equilibrium at $t=0$, a subsequent change in $\theta^*$ supported in the ball $B_r(x_0)$ does not affect tasks outside $B_{r+ct}(x_0)$ at time $t$. In steady state, with constant $w^*$, the response to a persistent localised source added to the right-hand side of (8) decays exponentially, up to an algebraic factor, over the screening length
:::

$$\lambda=(D/s)^{1/2}.\qquad (14)$$

As $m\to0$, propagation becomes instantaneous but exponentially weak at a distance. The second-order structure is what makes a delay proportional to distance in task space a testable prediction.

## 4.4 Testable predictions

The model yields six predictions that panel data could reject. Predictions 1 and 3 suppose that relative costs trend upwards at rate $g>0$.

::: {custom-style="Theorem"}
**Prediction 1 (Ordering and spacing).** Tasks with equal crews reach majority automation in increasing order of $R_i$, with spacing $(R_j-R_i)/g$. With unequal crews the order follows $R_i-\ln M_i$, and the spacing is $[R_j-R_i+\ln(M_i/M_j)]/g$.
:::

::: {custom-style="Theorem"}
**Prediction 2 (Anticipation).** If $h>0$, adoption and machine imports for near-frontier tasks rise between the announcement and the effective date of a wage revision. If $h=0$, the response begins at the effective date.
:::

::: {custom-style="Theorem"}
**Prediction 3 (Timing gradient).** For equal crews, $\partial t^*/\partial x_j=n_j/g$. With the SCS slopes, the delays per unit of skill and complexity stand in the ratio 0.67, and the advance per unit of intensity is 0.79 of the delay per unit of complexity.
:::

::: {custom-style="Theorem"}
**Prediction 4 (Overshooting).** Where $\mu^2<4ms$, cost shocks are followed by over-automation and partial reversal. Elsewhere, adjustment is monotone.
:::

::: {custom-style="Theorem"}
**Prediction 5 (Spillover delay).** After a programme that raises adoption in one task above its cost-justified level, adoption in neighbouring tasks rises with a delay of at least distance divided by $c$, and with an amplitude that decays over $\lambda$.
:::

::: {custom-style="Theorem"}
**Prediction 6 (Size of response).** A permanent rise of $\delta\psi$ in the relative cost of labour raises the long-run log-odds of adoption by $\delta\psi/s$ in every task, other things equal.
:::

Prediction 2 can be examined with customs records and factory panels around the wage revision of 2026. If adoption is driven instead by investment cycles, financing or buyers' mandates, it will not cluster around wage announcements. Staggered programmes would identify $c$ and $D$ under Prediction 5. Under Prediction 6, adoption measured before the revision and at several later dates would identify $s$ and $\tau$ jointly.

# 5. Data and Empirical Strategy

## 5.1 Adoption data

The illustration uses published adoption figures only. No published source reports adoption for all twelve tasks considered in SCS, but two sources provide partial information.

The first is the World Bank's Firm-level Adoption of Technology survey of 2019–20 (Gu, Nayyar and Sharma, 2021). It reports the share of garment firms that use more than basic technology in design, cutting, sewing and finishing. The shares were read from the bars of Figure 2-5 in that report. In sewing, 89% of firms were beyond basic technology, but only 9% used automated machines.

The second is an industry web page (iFactory, 2026), which reports the current adoption of automated cutting, RFID or barcode tracking, and AI inspection. Its publisher is a vendor of such systems. The page attributes the figures to a survey of 650 factories conducted in 2025–26 by the Bangladesh Garment Manufacturers and Exporters Association, an attribution that we could not confirm.

Table 3 lists the figures together with the cost index $R$ of the corresponding tasks. The index rests on the task scores and cost slopes of SCS, which are assumptions and not estimates. Because the two sources differ in date and definition, they are not pooled. In neither source does the group with the lowest index have the highest adoption.

::: {custom-style="Table Title"}
**Table 3.** Published adoption figures and the cost index
:::

| Source and period | Technology or stage | Index $R$ | Adoption |
|:-------|:---------|:---:|:---------|
| iFactory, 2025–26 | RFID or barcode tracking | −0.392 | 26% (woven 35%) |
| iFactory, 2025–26 | Automated cutting | −0.100 | 32% (woven 45%) |
| iFactory, 2025–26 | AI inspection | 0.790 | 12% (woven 15%) |
| World Bank, 2019–20 | Cutting (spreading, cutting) | −0.315 | 15% |
| World Bank, 2019–20 | Design (marker making) | −0.098 | 27% |
| World Bank, 2019–20 | Finishing (trimming, washing) | 0.101 | 7% |
| World Bank, 2019–20 | Sewing (three tasks) | 0.221 | 89% beyond basic; 9% automated |

::: {custom-style="Table Note"}
*Notes:* The index is the mean of $R$ over the SCS tasks named. World Bank figures are shares of firms beyond basic technology unless stated otherwise. Sources: iFactory (2026); Gu, Nayyar and Sharma (2021); Prince, Tabassum and Jahan (2026).
:::

## 5.2 Parameter values

Table 4 lists the parameters. The offset follows the statutory entry wage: BDT 8,000 from December 2018 (Dhaka Tribune, 2018), BDT 12,500 from December 2023 (Bangladesh Minimum Wage Board, 2023), and BDT 17,000 in the draft recommendation of December 2026 (The Financial Express, 2026), which had not been finalised at the time of writing. Following SCS, a change in the wage shifts $\psi$ by the logarithm of the wage ratio. The proposed increase therefore corresponds to $\ln(17{,}000/12{,}500)=0.3075$, which we call one wage step.

This convention holds machine prices and the exchange rate fixed. SCS applies it to 2023 and 2026. Its extension to 2018 is a stronger assumption, because the taka has since depreciated. No trend in $\psi$ is assumed after 2026.

::: {custom-style="Table Title"}
**Table 4.** Parameters and values used in the illustration
:::

| Symbol | Meaning | Units | Value |
|:----|:-----------|:-------|:-------------------|
| $n$ | Normal vector of the frontier | log cost per task unit | $(-0.1395,\ 0.1768,\ 0.1176)$; assumed in SCS |
| $\psi$ | Offset for a crew of $M_0=10.5$ | log cost | $-0.8507$ (2018 wage); $-0.4044$ (2023 wage); $-0.0969$ (proposed 2026 wage) |
| $s$ | Bounded rationality | log cost | 0.51 to 1.07; estimated in Section 6.1 |
| $h$ | Planning horizon | years | not identified; not used |
| $\tau$ | Adoption time constant | years | 1.0; range 0.5 to 2.0; assumed |
| $\zeta$ | Damping ratio | dimensionless | overdamped; 0.5 to 2 in simulations |
| $c$ | Signal speed | task units per year | 1.0 in simulations |

## 5.3 Estimation and conditional responses

The static relation (10) implies that the log-odds of adoption are linear in $R$ with slope $-1/s$ and intercept $\psi/s$. We estimate this relation by ordinary least squares for each source. The negative reciprocal of the slope gives $\hat s$. The negative ratio of the intercept to the slope gives an effective offset, the value of $R$ at which the fitted curve crosses one half. Comparison of the effective offset with the offset implied by the wage in force shows whether adoption appears to lead or lag the cost frontier.

The response to a change in cost can be computed from an observed level of adoption. In the overdamped case (7), a permanent shift $\delta\psi$ at time zero moves adoption from $A_0$ to

$$A(t)=\Lambda\!\Big(\ln\frac{A_0}{1-A_0}+\frac{\delta\psi}{s}\big(1-e^{-t/\tau}\big)\Big).\qquad (15)$$

This expression requires neither the crew size nor the cost index of the task. It does require $s$ and $\tau$, and it assumes that adoption had settled at $A_0$ before the shift. If adoption was still adjusting to earlier wage increases, the total increase would be larger.

# 6. Results

## 6.1 Estimates from published adoption

Table 5 and Figure 1 present the estimates. The slope is too imprecise for inference. Every confidence interval includes zero, so that the data place no upper bound on $s$. The estimate in the last row has the wrong sign, because most firms already used semi-automated sewing machines. The four fits with the expected sign give values of $\hat s$ between 0.51 and 1.07, which we adopt as a working range.

::: {custom-style="Table Title"}
**Table 5.** Static logit estimates from published adoption
:::

| Data | $N$ | Slope on $R$ | 95% CI | $\hat s$ | Effective offset | Model offset | Implied crew |
|:------------|:--:|:---:|:------:|:---:|:----:|:---:|:---:|
| iFactory, industry average | 3 | −0.94 | [−6.95, 5.07] | 1.07 | −1.247 | −0.404 | 4.5 |
| iFactory, woven factories | 3 | −1.13 | [−9.06, 6.81] | 0.89 | −0.657 | −0.404 | 8.2 |
| World Bank, automated sewing | 4 | −1.83 | [−9.07, 5.41] | 0.55 | −1.067 | −0.851 | 8.5 |
| World Bank, excluding sewing | 3 | −1.97 | [−43.68, 39.75] | 0.51 | −1.004 | −0.851 | 9.0 |
| World Bank, sewing beyond basic | 4 | 4.65 | [−17.65, 26.94] | — | — | −0.851 | — |

::: {custom-style="Table Note"}
*Notes:* Ordinary least squares on the log-odds of adoption. Confidence intervals use the $t$ distribution with one or two degrees of freedom. The model offset is for a crew of 10.5 workers at the wage in force at the time of the survey. The implied crew is the common equal-output crew at which the model offset equals the effective offset. The third row combines automated machines in sewing with technology beyond basic in the other stages.
:::

The data do not show whether adoption leads or lags the cost frontier. In the four fits with the expected sign, the effective offset lies below the model offset for a crew of 10.5 workers, which would indicate a lag. The difference is not statistically significant in any row ($p>0.25$). It would also vanish at a common crew of 4.5 to 9.0 workers. Published headcounts collected in SCS range from 4 to 15, although crews at equal output are larger where machines raise output. A lag, a smaller crew and a higher hurdle rate therefore cannot be distinguished. If crews differ across tasks, the slope is also biased.

A single cross-section carries no information about $\tau$, $h$, $\zeta$ or $D$. With three or four observations, a comparison of TTE with a diffusion model or an unrestricted logit would not be informative.

![**Figure 1.** Published adoption and fitted static logit curves. Panel (a): iFactory (2026). Panel (b): World Bank survey of 2019–20 (Gu, Nayyar and Sharma, 2021), fitted with automated sewing. The fitted slopes are not statistically different from zero.](out_v4/fig1_adoption.png){width=6.0in}

## 6.2 Response to the proposed wage

Table 6 and Figure 2 report the response of adoption to an increase in the entry wage from BDT 12,500 to BDT 17,000, computed from (15) with the iFactory industry averages as initial values. In the long run, automated cutting would rise from 32% to between 39% and 46%, RFID or barcode tracking from 26% to between 32% and 39%, and AI inspection from 12% to between 15% and 20%.

::: {custom-style="Table Title"}
**Table 6.** Modelled response of adoption to an increase in the entry wage from BDT 12,500 to BDT 17,000
:::

| Technology | Published adoption | After one year | Long run | Shift in $\psi$ to reach 50% | Shift in wage steps |
|:---------|:----:|:----:|:----:|:-----:|:----:|
| Automated cutting | 32% | 36–41% | 39–46% | 0.38–0.80 | 1.2–2.6 |
| RFID or barcode tracking | 26% | 30–34% | 32–39% | 0.53–1.11 | 1.7–3.6 |
| AI inspection | 12% | 14–17% | 15–20% | 1.01–2.12 | 3.3–6.9 |

::: {custom-style="Table Note"}
*Notes:* Ranges correspond to $s$ between 1.07 and 0.51, with $\tau=1$ year. They are scenario ranges and not confidence intervals. One wage step is 0.3075 log points. Machine prices, exchange rates and all other influences are held constant.
:::

The proposed wage does not bring any of the three technologies to majority use in this calculation. Automated cutting would require a shift of 1.2 to 2.6 times the proposed step. We do not convert these shifts into dates, because doing so would require a forecast of wages and machine prices, and we found no source that documents a trend in the price of garment machinery.

![**Figure 2.** Modelled response of adoption to the proposed wage. Initial values are the iFactory industry averages. Lines: $s=1.07$, $\tau=1$ year. Bands: $s$ from 0.51 to 1.07 and $\tau$ from 0.5 to 2 years.](out_v4/fig2_response.png){width=5.0in}

Any permanent change in relative cost acts in the same way as a change in the wage. With the cost components assumed in SCS, full exemption of machinery and parts from duty and taxes is equivalent to 35% of the proposed wage step, and the replacement of diesel generation by grid or battery supply to 8%. A surcharge of 10% on machine purchases would offset 19% of it. These ratios depend on the assumed cost components but not on $s$ or $\tau$.

Effects on employment, in total or by gender, cannot be quantified, because published data do not report employment by task.

## 6.3 Numerical illustration of overshooting and spillovers

The damping ratio and the signal speed are not identified. The simulations in this subsection illustrate the properties of the model and are not evidence about the industry. They use $s=1.07$ and $\tau=1$ year.

Figure 3 shows the response of a task at $A=\tfrac12$ to the proposed wage step. At $\zeta=0.5$, adoption overshoots its new equilibrium by about 16% and peaks 3.6 years after the step. The overshoot is 16.2% in the free-energy model and 16.0% in the LQ form. For $\zeta\ge1$ there is no overshoot, in line with Theorem 5.

![**Figure 3.** Response of the automation share of a task at $A=\tfrac12$ to the proposed wage step, for $\zeta\in\{0.5,1,2,\infty\}$. LQ form with $\tau=1$ year and $s=1.07$.](out_v4/fig3_step.png){width=5.4in}

Figures 4 and 5 show the response to a persistent local source, such as a demonstration programme, centred on AI inspection. The source enters the right-hand side of (8) as $sB(x_2,x_3)$, where $B$ is a Gaussian of unit height and unit width. It does not represent a change in relative cost. Because spillovers act on deviations from cost-justified adoption, a permanent change in cost moves adoption to its new cost-justified level and leaves no lasting spillover. With $\zeta=0.7$ and $c=1$ task unit per year, the screening length is 0.71. Neighbouring tasks respond in order of distance (Table 7), and the leading edge advances at 0.83 task units per year, within the bound of Theorem 6.

::: {custom-style="Table Title"}
**Table 7.** Simulated delay of spillovers from AI inspection
:::

| Task | Distance (task units) | Time to half of steady response (years) |
|:-----------|:-------:|:----------:|
| Laser washing | 2.1 | 1.1 |
| Multi-panel sewing | 2.2 | 1.2 |
| Pocket welting | 2.9 | 1.6 |
| Cutting-room tasks | 3.4–5.0 | 2.0–3.2 |

::: {custom-style="Table Note"}
*Notes:* Distance is measured in the complexity–skill plane. Each time refers to half of the steady response of the task itself.
:::

![**Figure 4.** Spillover wave from a persistent local source centred on AI inspection (star), at $t=0.5$, 1, 2 and 4 years. LQ form.](out_v4/fig4_wave.png){width=5.6in}

![**Figure 5.** Time for the response to reach 10% of its peak steady value, with the twelve SCS tasks projected onto the complexity–skill plane. Tasks marked ">8y" do not reach this common threshold, although they reach half of their own, smaller, steady response earlier (Table 7).](out_v4/fig5_arrival.png){width=5.2in}

# 7. Discussion

## 7.1 Implications

The illustration does not support policy targets or dates, but three observations follow from the analysis. First, adjustment is gradual. Even in the model, a 36% increase in the entry wage raises adoption of the three technologies in Table 6 by only 2 to 9 percentage points in the first year (with $\tau=1$ year), which leaves time to plan training alongside wage revisions. Second, if firms plan ahead, the effects of a policy begin when it becomes credible and not when it takes effect. Prediction 2 would show whether this is the case. Third, the principal constraint is measurement. An annual survey of adoption, crew size and employment by task would identify $s$, $\tau$ and $h$, and would allow effects on employment and on women to be measured.

## 7.2 Limitations

The analysis has five limitations. First, the parameters are weakly identified. The working range for $s$ comes from three or four observations per source, and the lead or lag, the time constant, the damping and the spillovers are not identified at all. Second, the adoption data are weak. The recent figures come from a vendor, and the World Bank figures date from 2019–20, cover broad stages and were read from a chart. Third, the task scores, cost slopes and cost components are assumptions taken from SCS, and the cost index depends on them. Fourth, the analysis is in partial equilibrium: output is constant, no new tasks appear, and wages and machine prices do not respond to automation. Fifth, global convergence of the inertial free-energy model is not established, because shares can reach the boundary in finite time.

## 7.3 Extensions

Several extensions merit further work. A continuity equation for labour, with a source term for new tasks, would introduce retraining and reinstatement. Stochastic forcing would yield distributions of crossing times. An anisotropic spillover metric would allow technology to diffuse more easily along some attributes than others. The planning horizon could be replaced by the solution of a discounted adjustment-cost problem. Finally, the model could be coupled across sectors through labour and capital markets, or applied to industries such as electronics, vehicles or food processing.

# 8. Conclusion

This paper has developed a dynamic generalisation of the Static Cost Substitution model of automation. The automation share is treated as a field over task space, and its dynamics are derived from a least-action principle with dissipation in the natural metric for shares. In the overdamped limit, the dynamics are exactly a logistic diffusion law driven by relative costs. With inertia, they are a damped Klein–Gordon equation plus a small velocity correction. The analysis characterises the static limit, stability, the timing of the adoption front, its variation across tasks, overshooting, and the propagation of spillovers at finite speed.

For the garment industry of Bangladesh, published adoption data are too sparse to identify the model, to test it against simpler alternatives, or to show whether adoption leads or lags the cost frontier. Conditional on published adoption levels and on a working range for one parameter, and with other factors held constant, the wage proposed for 2026 would raise the use of automated cutting from 32% to between 39% and 46% in the long run, with smaller increases for RFID tracking and AI inspection. The model provides a consistent framework that links costs, timing and spillovers. An empirical assessment awaits panel data on adoption, crew size and employment by task.

# Acknowledgements {-}

The author thanks Sadia Tabassum and Mirza Khursed Jahan, co-authors of the SCS study, and the HSTU Research Society for discussion and encouragement, and an anonymous reader for comments on an earlier version.

# Declaration of Competing Interest {-}

The author declares no competing interests.

# Data and Code Availability {-}

The code, the published adoption figures and their sources are available in the SCS-Model repository (https://github.com/The-Studio-of-Sadiq/SCS-Model), in the folders `tte_paper` and `scs_paper`. The script `tte_published.py` reproduces the numerical results in Sections 5 and 6. Versions 2 and 3 of this paper reported crossing dates, volumes of automated work and a forward shift of adoption. Those results were based on the SCS authors' own estimates of adoption and employment, which have been withdrawn. They are superseded by this version and should not be cited.

# References {-}

::: {custom-style="Bibliography"}
Abel, A. B., & Eberly, J. C. (1994). A unified model of investment under uncertainty. *American Economic Review, 84*(5), 1369–1384. https://doi.org/10.2307/2117777
:::

::: {custom-style="Bibliography"}
Acemoglu, D., & Autor, D. (2011). Skills, tasks and technologies: Implications for employment and earnings. In O. Ashenfelter & D. Card (Eds.), *Handbook of Labor Economics* (Vol. 4B, pp. 1043–1171). Elsevier. https://doi.org/10.1016/S0169-7218(11)02410-5
:::

::: {custom-style="Bibliography"}
Acemoglu, D., & Restrepo, P. (2018). The race between man and machine: Implications of technology for growth, factor shares, and employment. *American Economic Review, 108*(6), 1488–1542. https://doi.org/10.1257/aer.20160696
:::

::: {custom-style="Bibliography"}
Acemoglu, D., & Restrepo, P. (2019). Automation and new tasks: How technology displaces and reinstates labor. *Journal of Economic Perspectives, 33*(2), 3–30. https://doi.org/10.1257/jep.33.2.3
:::

::: {custom-style="Bibliography"}
Acemoglu, D., & Restrepo, P. (2020). Robots and jobs: Evidence from US labor markets. *Journal of Political Economy, 128*(6), 2188–2244. https://doi.org/10.1086/705716
:::

::: {custom-style="Bibliography"}
Amemiya, T. (1981). Qualitative response models: A survey. *Journal of Economic Literature, 19*(4), 1483–1536.
:::

::: {custom-style="Bibliography"}
Anderson, S. P., de Palma, A., & Thisse, J.-F. (1992). *Discrete Choice Theory of Product Differentiation*. MIT Press.
:::

::: {custom-style="Bibliography"}
Autor, D. H., & Dorn, D. (2013). The growth of low-skill service jobs and the polarization of the US labor market. *American Economic Review, 103*(5), 1553–1597.
:::

::: {custom-style="Bibliography"}
Autor, D. H., Levy, F., & Murnane, R. J. (2003). The skill content of recent technological change: An empirical exploration. *Quarterly Journal of Economics, 118*(4), 1279–1333.
:::

::: {custom-style="Bibliography"}
Bangladesh Labour Foundation, BRAC University, & Solidaridad Network Asia. (2025). *Assessment of Technological Transition in the Apparel Sector of Bangladesh and Its Impact on the Workers*. https://blfbd.com/assessment-of-technological-transition-in-apparel-sector-of-bangladesh-and-its-impact-on-the-workers/
:::

::: {custom-style="Bibliography"}
Bangladesh Minimum Wage Board. (2023). *Bangladesh Gazette: RMG Minimum Wage Structure 2023*. Department of Printing and Publications. https://www.dpp.gov.bd/upload_file/gazettes/51593_44441.pdf
:::

::: {custom-style="Bibliography"}
Bass, F. M. (1969). A new product growth for model consumer durables. *Management Science, 15*(5), 215–227.
:::

::: {custom-style="Bibliography"}
BRAC University, Ethical Trading Initiative Bangladesh, & GIZ. (2023). *Where Are the Women? A Study on the Declining Number of Women Workers in the Bangladesh RMG Industry*. https://www.ethicaltrade.org/resources/guidance-and-reports/where-are-women
:::

::: {custom-style="Bibliography"}
Centre for Policy Dialogue (CPD). (2026). *Is Bangladesh Ready for the Future of Work? Preparing the Labour Market for Automation, AI, and Structural Transition*. Dhaka: CPD.
:::

::: {custom-style="Bibliography"}
Charalampidis, N. (2024). Frictions and the diffusion of automation. *The Manchester School, 92*(2), 148–170. https://doi.org/10.1111/manc.12461
:::

::: {custom-style="Bibliography"}
Comin, D. A., Dmitriev, M., & Rossi-Hansberg, E. (2012). *The Spatial Diffusion of Technology* (NBER Working Paper No. 18534). National Bureau of Economic Research.
:::

::: {custom-style="Bibliography"}
Comin, D., & Hobijn, B. (2010). An exploration of technology diffusion. *American Economic Review, 100*(5), 2031–2059.
:::

::: {custom-style="Bibliography"}
Courant, R., & Hilbert, D. (1962). *Methods of Mathematical Physics, Vol. II: Partial Differential Equations*. Interscience.
:::

::: {custom-style="Bibliography"}
Dhaka Tribune. (2018, September). *Minimum wage for apparel workers set at Tk8,000*. https://www.dhakatribune.com/business/155501/minimum-wage-for-apparel-workers-set-at-tk8-000
:::

::: {custom-style="Bibliography"}
Dixit, A. K., & Pindyck, R. S. (1994). *Investment under Uncertainty*. Princeton University Press.
:::

::: {custom-style="Bibliography"}
Evans, L. C. (2010). *Partial Differential Equations* (2nd ed.). American Mathematical Society.
:::

::: {custom-style="Bibliography"}
Farmer, J. D., & Foley, D. (2009). The economy needs agent-based modelling. *Nature, 460*, 685–686.
:::

::: {custom-style="Bibliography"}
The Financial Express. (2026, December 12). *Draft recommendations propose Tk 17,000 minimum wage for RMG workers*. https://thefinancialexpress.com.bd/trade/draft-recommendations-propose-tk-17000-minimum-wage-for-rmg-workers
:::

::: {custom-style="Bibliography"}
Geroski, P. A. (2000). Models of technology diffusion. *Research Policy, 29*(4–5), 603–625.
:::

::: {custom-style="Bibliography"}
Goos, M., Manning, A., & Salomons, A. (2014). Explaining job polarization: Routine-biased technological change and offshoring. *American Economic Review, 104*(8), 2509–2526.
:::

::: {custom-style="Bibliography"}
Gould, J. P. (1968). Adjustment costs in the theory of investment of the firm. *Review of Economic Studies, 35*(1), 47–55. https://doi.org/10.2307/2974406
:::

::: {custom-style="Bibliography"}
Griliches, Z. (1957). Hybrid corn: An exploration in the economics of technological change. *Econometrica, 25*(4), 501–522.
:::

::: {custom-style="Bibliography"}
Gu, Y., Nayyar, G., & Sharma, S. (2021). *Gearing Up for the Future of Manufacturing in Bangladesh*. World Bank. https://documents1.worldbank.org/curated/en/702731624306432211/pdf/Gearing-Up-for-the-Future-of-Manufacturing-in-Bangladesh.pdf
:::

::: {custom-style="Bibliography"}
Hall, R. E. (2004). Measuring factor adjustment costs. *Quarterly Journal of Economics, 119*(3), 899–927.
:::

::: {custom-style="Bibliography"}
Hamermesh, D. S., & Pfann, G. A. (1996). Adjustment costs in factor demand. *Journal of Economic Literature, 34*(3), 1264–1292.
:::

::: {custom-style="Bibliography"}
Hodge, S. (2025). *Modeling Automation in Task Space* (Undergraduate Research Fellowship Working Paper, 2024–25). Center for Markets and Economic Opportunity, Coles College of Business, Kennesaw State University.
:::

::: {custom-style="Bibliography"}
Hofbauer, J., & Sigmund, K. (1998). *Evolutionary Games and Population Dynamics*. Cambridge University Press.
:::

::: {custom-style="Bibliography"}
iFactory. (2026). *Bangladesh RMG Industry Digital Transformation Roadmap: Adoption Rates & Capex Benchmarks*. https://ifactoryapp.com/industries/textile-manufacturing/bangladesh-rmg-industry-digital-transformation
:::

::: {custom-style="Bibliography"}
Kleinert, H. (2009). *Path Integrals in Quantum Mechanics, Statistics, Polymer Physics, and Financial Markets* (5th ed.). World Scientific.
:::

::: {custom-style="Bibliography"}
Knez, K. (2023). Technology diffusion and uneven development. *Journal of Evolutionary Economics, 33*(4), 1171–1195. https://doi.org/10.1007/s00191-023-00830-w
:::

::: {custom-style="Bibliography"}
Lucas, R. E. (1967). Adjustment costs and the theory of supply. *Journal of Political Economy, 75*(4), 321–334.
:::

::: {custom-style="Bibliography"}
Mansfield, E. (1961). Technical change and the rate of imitation. *Econometrica, 29*(4), 741–766.
:::

::: {custom-style="Bibliography"}
Mantegna, R. N., & Stanley, H. E. (1995). Scaling behaviour in the dynamics of an economic index. *Nature, 376*, 46–49.
:::

::: {custom-style="Bibliography"}
Mantegna, R. N., & Stanley, H. E. (2000). *An Introduction to Econophysics: Correlations and Complexity in Finance*. Cambridge University Press.
:::

::: {custom-style="Bibliography"}
Mattsson, L.-G., & Weibull, J. W. (2002). Probabilistic choice and procedurally bounded rationality. *Games and Economic Behavior, 41*(1), 61–78. https://doi.org/10.1016/S0899-8256(02)00014-3
:::

::: {custom-style="Bibliography"}
McFadden, D. (1974). Conditional logit analysis of qualitative choice behavior. In P. Zarembka (Ed.), *Frontiers in Econometrics* (pp. 105–142). Academic Press.
:::

::: {custom-style="Bibliography"}
Pazy, A. (1983). *Semigroups of Linear Operators and Applications to Partial Differential Equations*. Springer.
:::

::: {custom-style="Bibliography"}
Prince, G. K. K., Tabassum, S., & Jahan, M. K. (2026). *Mapping the Automation Frontier: A Task-Level Cost-Substitution Framework for Bangladesh's Ready-Made Garment Industry* (revised version 2, December 2026). https://github.com/The-Studio-of-Sadiq/SCS-Model/tree/main/scs_paper. First version: SSRN Working Paper No. 7765579, https://doi.org/10.2139/ssrn.7765579
:::

::: {custom-style="Bibliography"}
Shahshahani, S. (1979). *A New Mathematical Framework for the Study of Linkage and Selection*. Memoirs of the American Mathematical Society, 17(211).
:::

# Appendix A. Proofs

## A.1 Proof of Proposition 1

Let $\mathcal L=\tfrac m2w(\theta)\theta_t^2-\tfrac D2w^*\lvert\nabla\varphi\rvert^2-V(A(\theta))$ and let $\rho=\tfrac\mu2w\theta_t^2$ be the density of $\mathcal R$, with $w'(\theta)=A(1-A)(1-2A)$ and $dV/d\theta=s(\theta-\theta^*)w$. Since $\partial\mathcal L/\partial\theta_t=mw\theta_t$,

$$\tfrac{d}{dt}(mw\theta_t)=mw\theta_{tt}+mw'\theta_t^2.$$

Integration by parts under the natural condition $\partial_\nu\varphi=0$ gives the derivative of $\int_\Omega\mathcal L\,dx$ with respect to $\theta$, at fixed $\theta_t$, as $\tfrac m2w'\theta_t^2-s(\theta-\theta^*)w+\nabla\cdot(Dw^*\nabla\varphi)$. The Euler–Lagrange–Rayleigh equation is therefore

$$mw\theta_{tt}+\tfrac m2w'\theta_t^2+\mu w\theta_t+s(\theta-\theta^*)w-\nabla\cdot(Dw^*\nabla\varphi)=0.\qquad (A.1)$$

Division by $w$, with $w'/w=1-2A$, yields (6). For part (a), setting $m=0$ with uniform $\varphi$ gives the first line of (7). The second follows from $A_t=w\theta_t$ and $V'(A)=s(\theta-\theta^*)$. For part (b), the velocity-squared term is neglected. Since $w=w^*+O(\varphi)$, the spatial term in (6) becomes $-D\nabla^2\varphi-D\,(\nabla\ln w^*)\cdot\nabla\varphi$. Substituting $\theta_t=\varphi_t+\theta^*_t$ and $\theta_{tt}=\varphi_{tt}+\theta^*_{tt}$ gives (8). ∎

## A.2 Proof of Theorem 1

At an equilibrium the time derivatives vanish. Multiplying the stationary form of (6) by $w\varphi$ and integrating, with $\partial_\nu\varphi=0$, gives

$$D\int_\Omega w^*\lvert\nabla\varphi\rvert^2dx+s\int_\Omega w\varphi^2dx=0,$$

and hence $\varphi\equiv0$. The limit follows from $\Lambda(z/s)\to\mathbf 1[z>0]$ for $z\ne0$. ∎

## A.3 Proof of Theorem 2

(a) Equation (7) has the solution $\theta(t)=\theta^*+[\theta(0)-\theta^*]e^{-t/\tau}$, which is finite for all $t$, so that $A\in(0,1)$.

(b) Multiplying (A.1) by $\theta_t$ and integrating, with constant costs and Neumann conditions, gives the energy identity. The linearisation is the homogeneous form of (8), whose stability is shown in part (c). To see that the share can reach the boundary, write the uniform equation in terms of $A$:

$$mA_{tt}+\mu A_t+A(1-A)V'(A)+\frac m2\,\frac{2A-1}{A(1-A)}A_t^2=0.$$

Near $A=0$ this admits asymptotic solutions $A\sim C(T-t)^2$, which reach zero at the finite time $T$. Global convergence therefore requires an additional hypothesis.

(c) With constant costs, $w^*$ is positive, bounded and independent of time, and the operator $-(1/w^*)\nabla\cdot(w^*\nabla)$ with Neumann conditions is self-adjoint and non-negative in $L^2(\Omega)$ weighted by $w^*$. For $D>0$ the equation is a linear damped wave equation with a positive zeroth-order term, and well-posedness follows from semigroup theory (Pazy, 1983; Evans, 2010). For $D=0$ it is an ordinary differential equation at each point. A Neumann mode with eigenvalue $\kappa\ge0$ has the characteristic polynomial $m\lambda^2+\mu\lambda+s+D\kappa$. The real parts of its roots are bounded above, uniformly in $\kappa$, by $[-\mu+\sqrt{\max(\mu^2-4ms,0)}]/(2m)<0$. ∎

## A.4 Proof of Theorem 3

For linear $\psi$, $\theta^*_h=[\psi(t+h/2)-R]/s$ and its time derivative is $g/s$. In (7), a constant deviation $\varphi_p$ satisfies $0=g/s+\varphi_p/\tau$, so that $\varphi_p=-g\tau/s$. In (8), $s\varphi_p=-\mu g/s$ gives the same value and, since $\varphi_p$ is uniform, it satisfies (8) with or without the drift term. Hence $\theta_p=[\psi(t+h/2)-g\tau-R]/s=[\psi(t+\ell)-R]/s$, and deviations from $\theta_p$ decay by the argument of Theorem 2. Setting $\theta_p=0$ gives the front and (12). For the inertial free-energy model, $\theta_t=g/s$ along the moving solution to leading order, and the velocity-squared term adds approximately the offset $-(m/2s)(1-2A)(g/s)^2$. ∎

## A.5 Proof of Theorem 4

The derivative follows from (12). For the final statement, the solution of (7) is a weighted average of the initial value and past targets. If $\psi(t)\le\psi_\infty<R(x)$ for all $t$, then $\psi_h(t)\le\psi_\infty$ as well, and every target is negative. Since the initial log-odds are also negative, $\theta(t)<0$ for all $t$. ∎

## A.6 Proof of Theorem 5

The velocity-squared term is of second order around $\theta=\theta^*$, $\theta_t=0$, and $w=w^*$ to leading order, which gives the homogeneous form of (8). A mode with eigenvalue $\kappa$ satisfies $m\lambda^2+\mu\lambda+s+D\kappa=0$, whose roots are complex if and only if $\mu^2<4m(s+D\kappa)$. A uniform step excites only $\kappa=0$, for which the overshoot is the standard result for a damped linear oscillator. ∎

## A.7 Proof of Theorem 6

The principal part of (8) is $m\partial_t^2-D\nabla^2$, whose characteristic speed is $(D/m)^{1/2}$. Terms of lower order do not affect the domain of dependence (Courant and Hilbert, 1962; Evans, 2010). In steady state the response to a source satisfies $-D\nabla^2\varphi+s\varphi=f$. Away from the source and the boundary, its solution decays as $e^{-d/\lambda}$ with distance $d$, up to an algebraic factor, where $\lambda=(D/s)^{1/2}$. ∎

## A.8 Derivation of equation (15)

With a constant target after the shift, (7) gives $\theta(t)=\theta^*+(\theta_0-\theta^*)e^{-t/\tau}$. If the system is initially at rest, $\theta^*-\theta_0=\delta\psi/s$, and (15) follows. The same expression holds if a permanent factor outside the model, such as a different crew or cost of capital, shifts the target by a constant that is unaffected by the wage. It does not hold if $\theta_0$ is still adjusting to an earlier change.

# Appendix B. Numerical Methods

The static logit was estimated by ordinary least squares on the log-odds of adoption, and the responses in Table 6 were computed from (15). To compare the free-energy model with the LQ form, the spatially uniform versions of (6) and (8) were integrated with an adaptive Runge–Kutta method (relative tolerance $10^{-9}$) for the proposed wage step, from 17 initial values of $\theta$ between $-3$ and $1$, for $\zeta\in\{0.5,1\}$ and for both ends of the working range of $s$. The largest difference in adoption share is 0.001 at $s=1.07$ and 0.004 at $s=0.51$.

The spillover equation was solved on a $101\times101$ grid over $(x_2,x_3)\in[0,10]^2$ with reflecting (Neumann) boundaries and an explicit damped leapfrog scheme, with $\Delta x=0.1$ and $\Delta t=0.025$ years, within the Courant–Friedrichs–Lewy limit. The parameters satisfy $D=m$, so that $c=1$.

# Appendix C. A Conservative Four-Field Alternative

This appendix shows why the model has a single dynamical field and includes dissipation. Consider the alternative in which $H$, $L$, $A$ and $K$ are independent fields with Lagrangian

$$\mathcal L=\tfrac12(H_t^2+L_t^2+A_t^2+K_t^2)-\tfrac{b}{2}\lvert\nabla H\rvert^2-V,\qquad (C.1)$$

and bilinear potential $V=\omega L+rK+qA-\alpha HA-\beta HK+\gamma HL$, in which all coefficients are positive constants. This system has four defects. First, stationarity requires $H=-\omega/\gamma=q/\alpha=r/\beta$ simultaneously. With positive coefficients these conditions are contradictory, so that no equilibrium exists. Second, $V$ is linear in $L$, $A$ and $K$ and is therefore unbounded below. Its Hessian has a zero diagonal and non-zero off-diagonal entries and is indefinite, so that a stationary point would be a saddle even if one existed. Third, linearisation of the uniform system gives characteristic exponents $\nu$ that satisfy $\nu^4=\alpha^2+\beta^2+\gamma^2$, which always includes an exponentially growing mode. Fourth, without dissipation the system conserves energy, and its trajectories cannot settle at a cost-minimising configuration.

The model in Section 3 avoids these defects by replacing the bilinear potential with a convex free energy and by adding Rayleigh dissipation in the Fisher–Shahshahani metric.
