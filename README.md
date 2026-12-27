# STTAGARO

**S**patiotemporal **T**opological **T**ransformation **A**nalysis and **G**eometry-**A**ware **R**iemannian **O**ptimization (STTAGARO) is the framework of the paper

> *Topology- and Geometry-Aware Riemannian Optimization for Global Redundancy Resolution Along Prescribed Task Trajectories*, accepted for publication in the IEEE Transactions on Robotics.

The MATLAB implementation is being organized and will be released in this repository.

## Symbol List

Symbols are grouped by the level at which the paper introduces them, and each is defined in the paper. Bold symbols denote local coordinate representations, and section numbers refer to the paper.

Abbreviations: SMM, self-motion manifold; STESMM, stratified time-extended self-motion manifold; C-bundle DAG, directed acyclic graph of C-bundles; KNN, $K$-nearest neighbors; RTR, Riemannian trust region; tCG, truncated conjugate gradient.

### Kinematics and configuration space

| Symbol | Meaning |
|:--|:--|
| $n,\ m,\ r$ | number of DOF, task dimension, and redundancy $r=n-m$ |
| $\mathcal{Q},\ \boldsymbol{q}\in\mathbb{R}^{n}$ | configuration space and a joint configuration |
| $\mathcal{Q}_{\mathrm{adm}}$ | admissible set imposed by the joint limits |
| $f,\ \mathbf{J}(\boldsymbol{q})$ | forward kinematics map and its Jacobian |
| $\mathbf{N}(\boldsymbol{q})$ | orthonormal basis of $\ker\mathbf{J}(\boldsymbol{q})$ |
| $L_m$ | singular variety, where $\operatorname{rank}\mathbf{J}(\boldsymbol{q})\lt m$ |
| $\boldsymbol{x}(t),\ t\in[t_0,t_f]$ | task trajectory |
| $\mathcal{O},\ \sigma_{\mathrm{safe}}$ | obstacle set and safety margin |
| $d(\boldsymbol{q},\mathcal{O})$ | robot-body clearance |

### Topological level

| Symbol | Meaning |
|:--|:--|
| $\mathcal{M}_{\boldsymbol{x}}$ | self-motion set, the fiber $f^{-1}(\boldsymbol{x})$ |
| $M^{(\zeta)}_{\boldsymbol{x}},\ B(\boldsymbol{x})$ | SMM branch $\zeta$ and the number of branches |
| $\mathcal{D},\ \mathcal{D}^{\mathrm{reg}}$ | STESMM and its regular part |
| $t_c$ | critical time |
| $\Sigma_{t_c}$ | singular part of the critical fiber |
| $`\mathrm{MP}_{t_c},\ \mathrm{MP}^{\star}_{t_{c,i}}`$ | manifold portion and its gluing component |
| $\mathcal{C},\ \mathfrak{c}$ | C-bundle and C-bundle chain |
| $\mathcal{C}_{\mathrm{chain}}$ | geometric realization of a C-bundle chain |
| $G=(V,E)$ | C-bundle DAG |
| $V_{\mathrm{src}},\ V_{\mathrm{snk}}$ | source and sink C-bundle sets |
| $\mathcal{P},\ L$ | set of feasible C-bundle chains and their number $L=\lvert\mathcal{P}\rvert$ |

### Discretization

| Symbol | Meaning |
|:--|:--|
| $k,\ t_\kappa,\ T_s$ | number of sampling instants, their times, and the time step |
| $\Delta q_a$ | sampling step along redundant coordinate $a$ |
| $N_{s,a}$ | number of samples along redundant coordinate $a$ |
| $K$ | KNN neighbor count for branch segmentation |
| $d_{\mathrm{th}},\ \omega_t$ | spatiotemporal proximity threshold and its temporal weight |

### Differential-geometric level

| Symbol | Meaning |
|:--|:--|
| $\mathcal{N},\ \mathcal{N}^{(\ell)}$ | C-bundle chain manifold, the product of the time-ordered SMM branches $M_{i,h}$; that of chain $\ell$ |
| $\widetilde{\mathcal{N}}$ | enlarged domain of the convergence analysis (Section IV-E4) |
| $\mathbf{M}(\boldsymbol{q}),\ \epsilon$ | mass matrix of the null-space-aligned metric and its regularization parameter |
| $\mathcal{J},\ \mathcal{J}_m,\ \mathcal{J}^{\ast}$ | cost, manipulability cost, and near-optimal cost |
| $\boldsymbol{\varphi},\ \mathbf{V},\ \mathbf{D}$ | stacked joint configurations, velocity operator, and first-difference matrix |
| $\mathrm{grad}\ \mathcal{J},\ \mathrm{Hess}\ \mathcal{J}$ | Riemannian gradient and Hessian |
| $`R_x,\ \mathrm{Proj}_{M_{i,h}}`$ | retraction and projection onto SMM branch $M_{i,h}$ |
| $x_\nu,\ \boldsymbol{\eta}_\nu$ | iterate $\nu$ and its step |
| $\Delta,\ \Delta_\nu,\ \bar{\Delta},\ \Delta_0,\ \Delta_{\min}$ | trust-region radius (generic and at iterate $\nu$), its maximum, initial value, and minimum |
| $\rho_\nu,\ \rho'$ | ratio of actual to predicted decrease and acceptance threshold |
| $\delta_q$ | per-time-index null-space displacement that sets $\bar{\Delta}=\delta_q\sqrt{kr}$ |
| $\varepsilon_g,\ \varepsilon_R$ | gradient tolerance and retraction residual tolerance |
| $\theta_\nu,\ \bar{\theta}$ | tCG forcing tolerance and its cap |
| $r_{\mathrm{tub}},\ \delta_{\min}$ | uniform tubular radius and least branch separation |

## License

This project is licensed under the Apache License 2.0; see [LICENSE](LICENSE).
