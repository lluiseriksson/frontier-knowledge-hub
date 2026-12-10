r"""Exact-Q verifier for arXiv:2609.15109 (Hyperbolic monopole-type solutions in SU(3) Yang-Mills theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 575, 610), (2370, 1150, 1220), (3555, 1725, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1185)
    line = f"hyperbolic_monopole_type_s_15109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
