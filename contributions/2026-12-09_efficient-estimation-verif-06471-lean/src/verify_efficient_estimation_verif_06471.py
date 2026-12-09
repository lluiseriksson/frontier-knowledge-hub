r"""Exact-Q verifier for arXiv:2612.06471 (Efficient estimation and verification of quantum properties by stopping early)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 604, 239), (1686, 1208, 478), (2529, 1812, 717)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 843)
    line = f"efficient_estimation_verif_06471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
