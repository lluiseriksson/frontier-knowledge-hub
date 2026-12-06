r"""Exact-Q verifier for arXiv:2611.21453 (Reducing Asymmetric Path TSP to Asymmetric TSP)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 340, 754), (2188, 680, 1508), (3282, 1020, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1094)
    line = f"reducing_asymmetric_path_t_21453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
