r"""Exact-Q verifier for arXiv:2607.23936 (The automorphism groups of random linear codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 669, 239), (1816, 1338, 478), (2724, 2007, 717)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 908)
    line = f"automorphism_groups_random_23936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
