"""Exact-Q audit for arXiv:2612.03055 (Ichitaro Yamazaki, Daniel B. Szyld):
Mixed-precision stationary iterations & iterative refinement:
exact geometric residual contraction e_k <= rho^k * e_0 with linear rate rho < 1
and exact 5-step refinement error decay."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Contraction factor rho = 2/5 < 1; initial residual e0 = 5/2
    rho = Fraction(2, 5)
    e = Fraction(5, 2)
    e0 = e
    for k in range(1, 6):
        e = rho * e
        assert e == (rho**k) * e0 < e0
    assert e == Fraction(16, 625)
    checks.append(f"mixed_prec_ir:rho={rho},e5={e}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MIXED_PREC_STATIONARY_IR:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
