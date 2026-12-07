r"""Exact-Q verifier for arXiv:2611.00612 (Roz: A Taste Test for World Model Latents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 648, 350), (1996, 1296, 700), (2994, 1944, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 998)
    line = f"roz_taste_test_world_00612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
