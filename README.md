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
| $𝒬,\ 𝒒\inℝ^{n}$ | configuration space and a joint configuration |
| $𝒬_{\mathrm{adm}}$ | admissible set imposed by the joint limits |
| $f,\ 𝐉(𝒒)$ | forward kinematics map and its Jacobian |
| $𝐍(𝒒)$ | orthonormal basis of $\ker𝐉(𝒒)$ |
| $L_m$ | singular variety, where $\mathrm{rank}\ 𝐉(𝒒)\lt m$ |
| $𝒙(t),\ t\in[t_0,t_f]$ | task trajectory |
| $𝒪,\ \sigma_{\mathrm{safe}}$ | obstacle set and safety margin |
| $d(𝒒,𝒪)$ | robot-body clearance |

### Topological level

| Symbol | Meaning |
|:--|:--|
| $ℳ_{𝒙}$ | self-motion set, the fiber $f^{-1}(𝒙)$ |
| $M^{(\zeta)}_{𝒙},\ B(𝒙)$ | SMM branch $\zeta$ and the number of branches |
| $𝒟,\ 𝒟^{\mathrm{reg}}$ | STESMM and its regular part |
| $t_c$ | critical time |
| $\Sigma_{t_c}$ | singular part of the critical fiber |
| $`\mathrm{MP}_{t_c},\ \mathrm{MP}^{\star}_{t_{c,i}}`$ | manifold portion and its gluing component |
| $𝒞,\ 𝔠$ | C-bundle and C-bundle chain |
| $𝒞_{\mathrm{chain}}$ | geometric realization of a C-bundle chain |
| $G=(V,E)$ | C-bundle DAG |
| $V_{\mathrm{src}},\ V_{\mathrm{snk}}$ | source and sink C-bundle sets |
| $𝒫,\ L$ | set of feasible C-bundle chains and their number $L=\vert 𝒫\vert$ |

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
| $𝒩,\ 𝒩^{(\ell)}$ | C-bundle chain manifold, the product of the time-ordered SMM branches $M_{i,h}$; that of chain $\ell$ |
| $\widetilde{𝒩}$ | enlarged domain of the convergence analysis (Section IV-E4) |
| $𝐌(𝒒),\ \epsilon$ | mass matrix of the null-space-aligned metric and its regularization parameter |
| $𝒥,\ 𝒥_m,\ 𝒥^{\ast}$ | cost, manipulability cost, and near-optimal cost |
| $𝝋,\ 𝐕,\ 𝐃$ | stacked joint configurations, velocity operator, and first-difference matrix |
| $\mathrm{grad}\ 𝒥,\ \mathrm{Hess}\ 𝒥$ | Riemannian gradient and Hessian |
| $`R_x,\ \mathrm{Proj}_{M_{i,h}}`$ | retraction and projection onto SMM branch $M_{i,h}$ |
| $x_\nu,\ 𝜼_\nu$ | iterate $\nu$ and its step |
| $\Delta,\ \Delta_\nu,\ \bar{\Delta},\ \Delta_0,\ \Delta_{\min}$ | trust-region radius (generic and at iterate $\nu$), its maximum, initial value, and minimum |
| $\rho_\nu,\ \rho'$ | ratio of actual to predicted decrease and acceptance threshold |
| $\delta_q$ | per-time-index null-space displacement that sets $\bar{\Delta}=\delta_q\sqrt{kr}$ |
| $\varepsilon_g,\ \varepsilon_R$ | gradient tolerance and retraction residual tolerance |
| $\theta_\nu,\ \bar{\theta}$ | tCG forcing tolerance and its cap |
| $r_{\mathrm{tub}},\ \delta_{\min}$ | uniform tubular radius and least branch separation |

## License

This project is licensed under the Apache License 2.0; see [LICENSE](LICENSE).
