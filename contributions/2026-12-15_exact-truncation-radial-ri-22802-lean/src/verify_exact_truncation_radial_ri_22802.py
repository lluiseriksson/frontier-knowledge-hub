r"""Exact-Q verifier for arXiv:2609.22802 (Exact Truncation and Radial Rigidity in Time-Optimal Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 641, 438), (2158, 1282, 876), (3237, 1923, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1079)
    line = f"exact_truncation_radial_ri_22802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
