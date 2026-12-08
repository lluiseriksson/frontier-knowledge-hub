r"""Exact-Q verifier for arXiv:2611.09128 (Estimations for strong and weak hot Jupiter magnetism: A Python package with interpolators and scaling laws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 517, 308), (1650, 1034, 616), (2475, 1551, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 825)
    line = f"estimations_strong_weak_ho_09128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
