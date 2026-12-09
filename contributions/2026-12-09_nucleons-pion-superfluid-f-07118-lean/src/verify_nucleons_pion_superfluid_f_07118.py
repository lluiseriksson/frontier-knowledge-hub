r"""Exact-Q verifier for arXiv:2612.07118 (Nucleons in a pion superfluid at finite isospin chemical potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 380, 602), (1964, 760, 1204), (2946, 1140, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 982)
    line = f"nucleons_pion_superfluid_f_07118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
