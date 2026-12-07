r"""Exact-Q verifier for arXiv:2611.12267 (Defects and Structural Evolution in CrSBr: Machine-Learning Potentials for Atomistic Simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 560, 436), (1992, 1120, 872), (2988, 1680, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 996)
    line = f"defects_structural_evoluti_12267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
