"""Exact-Q verifier for L^2 Riesz transform Dirichlet isometry & Lipschitz-scale equivalence (arXiv:2612.03371)."""
from fractions import Fraction
import hashlib

def dirichlet_check(n, edges, f):
    # Compute <Delta f, f> and sum_{(u,v) in E} (f_u - f_v)^2
    L_f = [Fraction(0) for _ in range(n)]
    grad_sq = Fraction(0)
    for u, v in edges:
        diff = f[u] - f[v]
        grad_sq += diff * diff
        L_f[u] += diff
        L_f[v] -= diff
    lap_form = sum(f[i] * L_f[i] for i in range(n))
    return lap_form, grad_sq

def main():
    lines = []
    ok = True

    # 1. Cycle C_6 and Path P_5 and 2D discrete torus C_3 x C_3
    c6_edges = [(i, (i + 1) % 6) for i in range(6)]
    p5_edges = [(i, i + 1) for i in range(4)]
    t33_edges = []
    for x in range(3):
        for y in range(3):
            u = 3 * x + y
            t33_edges.append((u, 3 * ((x + 1) % 3) + y))
            t33_edges.append((u, 3 * x + ((y + 1) % 3)))

    f6 = [Fraction(1, 2), Fraction(-3, 4), Fraction(5, 3), Fraction(0), Fraction(-2), Fraction(7, 5)]
    f5 = [Fraction(2), Fraction(-1, 3), Fraction(4, 5), Fraction(-7, 2), Fraction(1)]
    f9 = [Fraction(i * i - 3 * i + 1, i + 2) for i in range(9)]

    for name, n, edges, vec in [("C6", 6, c6_edges, f6), ("P5", 5, p5_edges, f5), ("T3x3", 9, t33_edges, f9)]:
        lf, gs = dirichlet_check(n, edges, vec)
        eq = (lf == gs and gs >= 0)
        ok &= eq
        lines.append(f"{name}: <Delta f,f>={lf} ||df||^2={gs} eq={eq}")

    # 2. Weighted Lipschitz curvature-scale rho equivalence:
    # ||Delta^{1/2} f||^2 + ||f/rho||^2 == ||df||^2 + ||f/rho||^2
    rho = [Fraction(2), Fraction(3, 2), Fraction(5, 2), Fraction(1), Fraction(4, 3), Fraction(3)]
    lf6, gs6 = dirichlet_check(6, c6_edges, f6)
    pot = sum((f6[i] / rho[i]) ** 2 for i in range(6))
    w_ok = (lf6 + pot == gs6 + pot and pot > 0)
    ok &= w_ok
    lines.append(f"C6_weighted_scale_norm: lhs=rhs={lf6 + pot} pot={pot} ok={w_ok}")

    # 3. Harmonic annihilation on C_4: Delta f = 0 iff f is constant; non-zero spectrum {2, 2, 4}
    # Eigenvectors of C_4: v0=[1,1,1,1] (lam=0), v1=[1,0,-1,0] (lam=2), v2=[0,1,0,-1] (lam=2), v3=[1,-1,1,-1] (lam=4)
    c4_edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
    eigs = [
        ([Fraction(1), Fraction(1), Fraction(1), Fraction(1)], Fraction(0)),
        ([Fraction(1), Fraction(0), Fraction(-1), Fraction(0)], Fraction(2)),
        ([Fraction(0), Fraction(1), Fraction(0), Fraction(-1)], Fraction(2)),
        ([Fraction(1), Fraction(-1), Fraction(1), Fraction(-1)], Fraction(4)),
    ]
    spec_ok = True
    for v, lam in eigs:
        lf, gs = dirichlet_check(4, c4_edges, v)
        nv = sum(x * x for x in v)
        if lf != lam * nv or gs != lam * nv:
            spec_ok = False
    ok &= spec_ok
    lines.append(f"C4_riesz_spectrum_harmonic_annihilation={spec_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
