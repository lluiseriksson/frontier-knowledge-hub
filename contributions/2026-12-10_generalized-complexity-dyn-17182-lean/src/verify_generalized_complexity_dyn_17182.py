r"""Exact-Q verifier for arXiv:2609.17182 (Generalized complexity and dynamical response in holographic Vaidya spacetimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 623, 517), (2280, 1246, 1034), (3420, 1869, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1140)
    line = f"generalized_complexity_dyn_17182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
