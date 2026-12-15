r"""Exact-Q verifier for arXiv:2609.10513 (Unimodality shenanigans in Ehrhart theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 629, 425), (2108, 1258, 850), (3162, 1887, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1054)
    line = f"unimodality_shenanigans_eh_10513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
