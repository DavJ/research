# Single biquaternion phase and universal metrics: conditional theorem and torsion obstruction

Editorial UBT follow-up to FINAL_SCAN_SALVAGE.md, 2026-12-21. This is a local kinematic construction, not a derivation of the UBT action or a claim of novelty. Assumes the symmetric scalar pairing is a fixed nondegenerate complex bilinear form eta on the four-complex-dimensional biquaternion vector space (not a Hermitian pairing); assumes unrestricted so(eta,C) vector-representation connection, not just SO(2), conjugation, or a connection restricted by UBT dynamical equations.

## Conditional equivalence

Let g be a nondegenerate symmetric complex metric and E any local coframe with E^T eta E=g, possible by local complex congruence. Seek E_mu=D_mu Theta where D=d+Omega, Omega^T eta+eta Omega=0. Define q=Theta^T eta Theta/2. Then dq_mu=Theta^T eta E_mu; hence g^{-1}(dq,dq)=2q.

Conversely, given q solving this eikonal equation with q!=0, define Theta=E g^{-1}dq (matrix E has E_mu as columns). Then Theta^T eta Theta=2q and Theta^T eta E_mu=partial_mu q. Let w_mu=E_mu-partial_mu Theta. Orthogonality Theta^T eta w_mu=0 follows by differentiation of the squared norm. Set

Omega_mu=(w_mu Theta^T eta-Theta w_mu^T eta)/(2q).

It is eta-skew, and Omega_mu Theta=w_mu. Therefore D_mu Theta=E_mu and its Gram metric is precisely g. All other solutions differ by an eta-skew K_mu annihilating Theta (stabilizer freedom, three complex components per mu for q!=0). This is necessary and sufficient on the non-null sector, subject to existence of q.

## Existence and scope

For a smooth real pseudo-Riemannian metric choose local Gaussian normal coordinates with non-null unit normal and signed g^{tt}=epsilon=+/-1. Choose t shifted so t!=0. Then q=epsilon*t²/2 solves the equation. For any nondegenerate real-analytic complex symmetric metric (coefficients complex-valued), choose a real linear coordinate direction whose dual covector has g^{tt}!=0 at the point, and prescribe constant q0!=0 on the initial t=0 surface. There is a nonzero complex p_t solving g^{tt} p_t²=2q0 when transverse derivatives vanish. The derivative of the PDE with respect to p_t is nonzero. The analytic implicit function theorem and Cauchy-Kovalevskaya applied on the local complexification give a local analytic solution; restrict to the real coordinate domain. Reference for analytic existence: https://encyclopediaofmath.org/wiki/Cauchy-Kovalevskaya_theorem . For arbitrary merely smooth complex metrics no general existence claim is made here; global topology and null q excluded. A free GL(4,C) connection would trivially represent any local coframe via a constant nonzero Theta and Omega_mu Theta=E_mu, but does not in general preserve eta. That is not the selected construction.

## Torsion-free no-go

T=DE=D²Theta=F Theta. If the metric-compatible connection is torsion-free with invertible E, it is the Levi-Civita connection transported to the coframe. Define V=E^{-1}Theta, so nabla_mu V^nu=delta_mu^nu. Equivalently Hess_g q=g. Commuting derivatives gives R(X,Y)V=0. For a nonzero constant sectional curvature K, R(X,Y)V=K(g(Y,V)X-g(X,V)Y); vanishing for all X,Y implies V=0 at each point, contradicting nabla V=Id on the patch. Thus even de Sitter and anti-de Sitter fail the torsion-free ansatz in dimension >1. The representation theorem requires a generally torsionful independent connection, so one must not identify its curvature F with the metric's Levi-Civita curvature.

## Explicit FLRW example

Signature (+---), e^0=dt, e^i=a(t)dx^i, theta=t e_0 with t!=0. Then the construction gives Omega^i_0=Omega^0_i=(a/t)dx^i (other components zero), reproduces any smooth nonzero scale factor a(t), q=t²/2. T^i=(a'-a/t)dt wedge dx^i; T=0 in this specific lift iff a=Ct. For a=exp(Ht), H!=0, this connection reproduces the de Sitter metric but is not its Levi-Civita connection, irrespective of the occasional zero of this expression at one t. The no-go above excludes all torsion-free lifts for constant nonzero sectional curvature, not merely this ansatz.

## Interpretation for UBT

One algebra-valued phase is sufficient for local representation with a free compatible connection in the stated cases. The construction consumes the desired metric as input to determine the connection: it does not explain the origin of the geometry from information. A restricted UBT gauge algebra must separately pass surjectivity of the map Omega -> Omega Theta onto Theta-perpendicular; SO(2) alone has image dimension at most one complex, so this general reconstruction cannot be asserted for it. Next: derive/compare admissible connection dynamics, torsion modes and action against existing UBT results. Do not equate this with a proof of emergence. No new phase count beyond the algebraic field assumed, no Lean/CI.

Reproduce with phase_metric_checks.py (local SymPy PASS: eikonal, metric compatibility, reconstruction, FLRW torsion, curvature identity, algebraic lift).
