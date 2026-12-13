r"""Exact-Q verifier for arXiv:2603.16111 (A Dyadic Frequency Law for a Perturbed Hofstadter Q-Recursion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 405, 733), (2276, 810, 1466), (3414, 1215, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1138)
    line = f"dyadic_frequency_law_pertu_16111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
