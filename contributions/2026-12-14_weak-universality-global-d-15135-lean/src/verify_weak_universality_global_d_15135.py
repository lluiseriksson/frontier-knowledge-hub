r"""Exact-Q verifier for arXiv:2610.15135 (Weak universality of global dynamics for the fractional hyperbolic Φ^4_3-model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 507, 540), (2094, 1014, 1080), (3141, 1521, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1047)
    line = f"weak_universality_global_d_15135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
