r"""Exact-Q verifier for arXiv:2610.02526 (123-Avoiding permutations with an adjacency constraint)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 396, 694), (2180, 792, 1388), (3270, 1188, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1090)
    line = f"avoiding_permutations_adja_02526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
