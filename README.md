# STTAGARO

**S**patiotemporal **T**opological **T**ransformation **A**nalysis and **G**eometry-**A**ware **R**iemannian **O**ptimization (STTAGARO) is the framework of the paper

> *Topology- and Geometry-Aware Riemannian Optimization for Global Redundancy Resolution Along Prescribed Task Trajectories*, accepted for publication in the IEEE Transactions on Robotics.

The MATLAB implementation is being organized and will be released in this repository.

## Symbol List

Symbols are grouped by the level at which the paper introduces them, and each is defined in the paper. They are typeset in the fonts of the paper; bold symbols denote local coordinate representations, and section numbers refer to the paper.

Abbreviations: SMM, self-motion manifold; STESMM, stratified time-extended self-motion manifold; C-bundle DAG, directed acyclic graph of C-bundles; KNN, *K*-nearest neighbors; RTR, Riemannian trust region; tCG, truncated conjugate gradient.

<!-- symbols:start -->

### Kinematics and configuration space

| Symbol | Meaning |
|:--|:--|
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/k01.svg"><img src="docs/symbols/light/k01.svg" alt="n,\ m,\ r" align="middle"></picture> | number of DOF, task dimension, and redundancy <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/k01m1.svg"><img src="docs/symbols/light/k01m1.svg" alt="r=n-m" align="middle"></picture> |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/k02.svg"><img src="docs/symbols/light/k02.svg" alt="\mathcal{Q},\ \boldsymbol{q}\in\R^{n}" align="middle"></picture> | configuration space and a joint configuration |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/k03.svg"><img src="docs/symbols/light/k03.svg" alt="\mathcal{Q}_{\mathrm{adm}}" align="middle"></picture> | admissible set imposed by the joint limits |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/k04.svg"><img src="docs/symbols/light/k04.svg" alt="f,\ \mathbf{J}(\boldsymbol{q})" align="middle"></picture> | forward kinematics map and its Jacobian |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/k05.svg"><img src="docs/symbols/light/k05.svg" alt="\mathbf{N}(\boldsymbol{q})" align="middle"></picture> | orthonormal basis of <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/k05m1.svg"><img src="docs/symbols/light/k05m1.svg" alt="\Ker\mathbf{J}(\boldsymbol{q})" align="middle"></picture> |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/k06.svg"><img src="docs/symbols/light/k06.svg" alt="L_m" align="middle"></picture> | singular variety, where <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/k06m1.svg"><img src="docs/symbols/light/k06m1.svg" alt="\rank\mathbf{J}(\boldsymbol{q})&lt;m" align="middle"></picture> |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/k07.svg"><img src="docs/symbols/light/k07.svg" alt="\boldsymbol{x}(t),\ t\in[t_0,t_f]" align="middle"></picture> | task trajectory |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/k08.svg"><img src="docs/symbols/light/k08.svg" alt="\mathcal{O},\ \sigma_{\mathrm{safe}}" align="middle"></picture> | obstacle set and safety margin |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/k09.svg"><img src="docs/symbols/light/k09.svg" alt="d(\boldsymbol{q},\mathcal{O})" align="middle"></picture> | robot-body clearance |

### Topological level

| Symbol | Meaning |
|:--|:--|
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/t01.svg"><img src="docs/symbols/light/t01.svg" alt="\SMM_{\boldsymbol{x}}" align="middle"></picture> | self-motion set, the fiber <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/t01m1.svg"><img src="docs/symbols/light/t01m1.svg" alt="f^{-1}(\boldsymbol{x})" align="middle"></picture> |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/t02.svg"><img src="docs/symbols/light/t02.svg" alt="M^{(\zeta)}_{\boldsymbol{x}},\ B(\boldsymbol{x})" align="middle"></picture> | SMM branch <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/t02m1.svg"><img src="docs/symbols/light/t02m1.svg" alt="\zeta" align="middle"></picture> and the number of branches |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/t03.svg"><img src="docs/symbols/light/t03.svg" alt="\STESMM,\ \STESMM^{\mathrm{reg}}" align="middle"></picture> | STESMM and its regular part |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/t04.svg"><img src="docs/symbols/light/t04.svg" alt="t_c" align="middle"></picture> | critical time |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/t05.svg"><img src="docs/symbols/light/t05.svg" alt="\Sigma_{t_c}" align="middle"></picture> | singular part of the critical fiber |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/t06.svg"><img src="docs/symbols/light/t06.svg" alt="\mathrm{MP}_{t_c},\ \mathrm{MP}^{\star}_{t_{c,i}}" align="middle"></picture> | manifold portion and its gluing component |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/t07.svg"><img src="docs/symbols/light/t07.svg" alt="\mathcal{C},\ \mathfrak{c}" align="middle"></picture> | C-bundle and C-bundle chain |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/t08.svg"><img src="docs/symbols/light/t08.svg" alt="\mathcal{C}_{\mathrm{chain}}" align="middle"></picture> | geometric realization of a C-bundle chain |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/t09.svg"><img src="docs/symbols/light/t09.svg" alt="G=(V,E)" align="middle"></picture> | C-bundle DAG |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/t10.svg"><img src="docs/symbols/light/t10.svg" alt="V_{\mathrm{src}},\ V_{\mathrm{snk}}" align="middle"></picture> | source and sink C-bundle sets |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/t11.svg"><img src="docs/symbols/light/t11.svg" alt="\mathcal{P},\ L" align="middle"></picture> | set of feasible C-bundle chains and their number <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/t11m1.svg"><img src="docs/symbols/light/t11m1.svg" alt="L=&#124;\mathcal{P}&#124;" align="middle"></picture> |

### Discretization

| Symbol | Meaning |
|:--|:--|
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/d01.svg"><img src="docs/symbols/light/d01.svg" alt="k,\ t_\kappa,\ T_s" align="middle"></picture> | number of sampling instants, their times, and the time step |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/d02.svg"><img src="docs/symbols/light/d02.svg" alt="\Delta q_a" align="middle"></picture> | sampling step along redundant coordinate <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/d02m1.svg"><img src="docs/symbols/light/d02m1.svg" alt="a" align="middle"></picture> |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/d03.svg"><img src="docs/symbols/light/d03.svg" alt="N_{s,a}" align="middle"></picture> | number of samples along redundant coordinate <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/d03m1.svg"><img src="docs/symbols/light/d03m1.svg" alt="a" align="middle"></picture> |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/d04.svg"><img src="docs/symbols/light/d04.svg" alt="K" align="middle"></picture> | KNN neighbor count for branch segmentation |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/d05.svg"><img src="docs/symbols/light/d05.svg" alt="d_{\mathrm{th}},\ \omega_t" align="middle"></picture> | spatiotemporal proximity threshold and its temporal weight |

### Differential-geometric level

| Symbol | Meaning |
|:--|:--|
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g01.svg"><img src="docs/symbols/light/g01.svg" alt="\mathcal{N},\ \mathcal{N}^{(\ell)}" align="middle"></picture> | C-bundle chain manifold, the product of the time-ordered SMM branches <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g01m1.svg"><img src="docs/symbols/light/g01m1.svg" alt="M_{i,h}" align="middle"></picture>; that of chain <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g01m2.svg"><img src="docs/symbols/light/g01m2.svg" alt="\ell" align="middle"></picture> |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g02.svg"><img src="docs/symbols/light/g02.svg" alt="\widetilde{\mathcal{N}}" align="middle"></picture> | enlarged domain of the convergence analysis (Section IV-E4) |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g03.svg"><img src="docs/symbols/light/g03.svg" alt="\mathbf{M}(\boldsymbol{q}),\ \epsilon" align="middle"></picture> | mass matrix of the null-space-aligned metric and its regularization parameter |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g04.svg"><img src="docs/symbols/light/g04.svg" alt="\mathcal{J},\ \mathcal{J}_m,\ \mathcal{J}^{*}" align="middle"></picture> | cost, manipulability cost, and near-optimal cost |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g05.svg"><img src="docs/symbols/light/g05.svg" alt="\boldsymbol{\varphi},\ \mathbf{V},\ \mathbf{D}" align="middle"></picture> | stacked joint configurations, velocity operator, and first-difference matrix |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g06.svg"><img src="docs/symbols/light/g06.svg" alt="\grad\mathcal{J},\ \Hess\mathcal{J}" align="middle"></picture> | Riemannian gradient and Hessian |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g07.svg"><img src="docs/symbols/light/g07.svg" alt="R_x,\ \Proj_{M_{i,h}}" align="middle"></picture> | retraction and projection onto SMM branch <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g07m1.svg"><img src="docs/symbols/light/g07m1.svg" alt="M_{i,h}" align="middle"></picture> |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g08.svg"><img src="docs/symbols/light/g08.svg" alt="x_\nu,\ \boldsymbol{\eta}_\nu" align="middle"></picture> | iterate <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g08m1.svg"><img src="docs/symbols/light/g08m1.svg" alt="\nu" align="middle"></picture> and its step |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g09.svg"><img src="docs/symbols/light/g09.svg" alt="\Delta,\ \Delta_\nu,\ \bar{\Delta},\ \Delta_0,\ \Delta_{\min}" align="middle"></picture> | trust-region radius (generic and at iterate <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g09m1.svg"><img src="docs/symbols/light/g09m1.svg" alt="\nu" align="middle"></picture>), its maximum, initial value, and minimum |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g10.svg"><img src="docs/symbols/light/g10.svg" alt="\rho_\nu,\ \rho&#x27;" align="middle"></picture> | ratio of actual to predicted decrease and acceptance threshold |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g11.svg"><img src="docs/symbols/light/g11.svg" alt="\delta_q" align="middle"></picture> | per-time-index null-space displacement that sets <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g11m1.svg"><img src="docs/symbols/light/g11m1.svg" alt="\bar{\Delta}=\delta_q\sqrt{kr}" align="middle"></picture> |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g12.svg"><img src="docs/symbols/light/g12.svg" alt="\varepsilon_g,\ \varepsilon_R" align="middle"></picture> | gradient tolerance and retraction residual tolerance |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g13.svg"><img src="docs/symbols/light/g13.svg" alt="\theta_\nu,\ \bar{\theta}" align="middle"></picture> | tCG forcing tolerance and its cap |
| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/g14.svg"><img src="docs/symbols/light/g14.svg" alt="r_{\mathrm{tub}},\ \delta_{\min}" align="middle"></picture> | uniform tubular radius and least branch separation |

<!-- symbols:end -->

## License

This project is licensed under the Apache License 2.0; see [LICENSE](LICENSE).
