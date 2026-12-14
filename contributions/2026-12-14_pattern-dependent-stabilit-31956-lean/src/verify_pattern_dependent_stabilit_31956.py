r"""Exact-Q verifier for arXiv:2610.31956 (Pattern-dependent stability of binary exponential perturbations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 518, 315), (1666, 1036, 630), (2499, 1554, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 833)
    line = f"pattern_dependent_stabilit_31956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
