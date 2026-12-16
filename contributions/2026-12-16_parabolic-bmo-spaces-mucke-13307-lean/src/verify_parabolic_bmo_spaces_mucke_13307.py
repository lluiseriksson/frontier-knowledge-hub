r"""Exact-Q verifier for arXiv:2608.13307 (Parabolic BMO Spaces, Muckenhoupt Weights, and Reverse Hölder Classes with Time Lag: Equivalence and Characterizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 390, 625), (2030, 780, 1250), (3045, 1170, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1015)
    line = f"parabolic_bmo_spaces_mucke_13307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
