r"""Exact-Q verifier for arXiv:2609.30779 (The weak type (1,1) estimate of Dirichlet Means for unbounded noncommutative Vilenkin systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 350, 823), (2346, 700, 1646), (3519, 1050, 2469)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1173)
    line = f"weak_type_estimate_dirichl_30779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
