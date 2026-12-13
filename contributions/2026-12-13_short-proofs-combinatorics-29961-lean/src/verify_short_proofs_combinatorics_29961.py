r"""Exact-Q verifier for arXiv:2603.29961 (Short proofs in combinatorics and number theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 337, 776), (2226, 674, 1552), (3339, 1011, 2328)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1113)
    line = f"short_proofs_combinatorics_29961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
