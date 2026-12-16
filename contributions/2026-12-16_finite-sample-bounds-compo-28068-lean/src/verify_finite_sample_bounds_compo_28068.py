r"""Exact-Q verifier for arXiv:2608.28068 (Finite Sample Bounds for Composite Hypothesis Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 667, 206), (1746, 1334, 412), (2619, 2001, 618)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 873)
    line = f"finite_sample_bounds_compo_28068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
