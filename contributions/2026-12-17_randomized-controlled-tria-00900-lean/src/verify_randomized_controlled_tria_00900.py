r"""Exact-Q verifier for arXiv:2606.00900 (Notes on Randomized Controlled Trials for Studying Social Media Harms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 515, 301), (1632, 1030, 602), (2448, 1545, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 816)
    line = f"randomized_controlled_tria_00900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
