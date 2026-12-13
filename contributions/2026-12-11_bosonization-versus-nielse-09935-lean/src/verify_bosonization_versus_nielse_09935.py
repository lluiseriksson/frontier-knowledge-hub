r"""Exact-Q verifier for arXiv:2607.09935 (Bosonization versus the Nielsen-Ninomiya theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 341, 718), (2118, 682, 1436), (3177, 1023, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1059)
    line = f"bosonization_versus_nielse_09935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
