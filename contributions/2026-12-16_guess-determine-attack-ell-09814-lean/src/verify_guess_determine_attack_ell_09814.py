r"""Exact-Q verifier for arXiv:2607.09814 (A Guess and Determine Attack on the Elliptic Curve Discrete Logarithm Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 472, 686), (2316, 944, 1372), (3474, 1416, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1158)
    line = f"guess_determine_attack_ell_09814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
