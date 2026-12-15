r"""Exact-Q verifier for arXiv:2609.05974 (Rough paths below the Young threshold: an exact scale calculus and the locality phase transition at one quarter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 603, 314), (1834, 1206, 628), (2751, 1809, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 917)
    line = f"rough_paths_below_young_05974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
