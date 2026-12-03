"""Exact-Q audit for arXiv:2612.03113 (Jin Wu, Xinquan Huang, Paris Perdikaris):
Iterative physics-informed corrections (IterCorr) for PDE solving:
exact linear-PDE residual telescoping r_K = r_0 - sum_{k=0}^{K-1} L(c_k) and
exact convergence when each stage halves residual."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Linear operator L(u) = 3*u; target f = 15 (exact solution u* = 5); start u_0 = 1 (r_0 = 12)
    u = Fraction(1)
    f = Fraction(15)
    L = lambda v: 3 * v
    corrs = []
    for _ in range(4):
        r = f - L(u)
        c = r / 6  # halves residual each stage: L(c) = r/2
        u = u + c
        corrs.append(c)
    assert f - L(u) == (f - L(Fraction(1))) / (2**4) == Fraction(3, 4)
    assert u - Fraction(1) == sum(corrs)
    checks.append(f"itercorr_4stage:u4={u},r4={f-L(u)},sum_c={sum(corrs)}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ITERCORR_PDE_RESIDUAL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
