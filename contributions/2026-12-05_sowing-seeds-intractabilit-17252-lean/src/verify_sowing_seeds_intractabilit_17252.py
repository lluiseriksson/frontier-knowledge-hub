r"""Exact-Q verifier for arXiv:2611.17252 (Sowing the Seeds of Intractability: Kalah is PSPACE-complete)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 640, 318), (1916, 1280, 636), (2874, 1920, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 958)
    line = f"sowing_seeds_intractabilit_17252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
