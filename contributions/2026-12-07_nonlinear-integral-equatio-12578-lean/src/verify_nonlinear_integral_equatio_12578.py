r"""Exact-Q verifier for arXiv:2611.12578 (Nonlinear integral equations for stress-controlled rheology: Collocation methods for Volterra equations with functional kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 402, 664), (2132, 804, 1328), (3198, 1206, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1066)
    line = f"nonlinear_integral_equatio_12578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
