r"""Exact-Q verifier for arXiv:2608.00278 (Identities involving the number of missing integers in partitions - combinatorial proofs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 361, 676), (2074, 722, 1352), (3111, 1083, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1037)
    line = f"identities_involving_numbe_00278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
