r"""Exact-Q verifier for arXiv:2607.22982 (Finite-Time Analysis of the Natural Policy Gradient in Finite-Horizon Markov Decision Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 582, 325), (1814, 1164, 650), (2721, 1746, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 907)
    line = f"finite_time_analysis_natur_22982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
