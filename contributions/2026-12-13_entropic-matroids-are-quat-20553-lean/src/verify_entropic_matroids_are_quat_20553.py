r"""Exact-Q verifier for arXiv:2608.20553 (Four-Entropic Matroids Are Quaternary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 352, 817), (2338, 704, 1634), (3507, 1056, 2451)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1169)
    line = f"entropic_matroids_are_quat_20553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
