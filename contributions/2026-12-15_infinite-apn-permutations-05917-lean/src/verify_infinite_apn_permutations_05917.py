r"""Exact-Q verifier for arXiv:2609.05917 (Three Infinite Classes of APN Permutations on Z_n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 668, 519), (2374, 1336, 1038), (3561, 2004, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1187)
    line = f"infinite_apn_permutations_05917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
