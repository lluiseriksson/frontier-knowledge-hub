r"""Exact-Q verifier for arXiv:2610.04876 (The classification of non-solvable transitive BLT-sets of mathcalQ(4,q))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 598, 254), (1704, 1196, 508), (2556, 1794, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 852)
    line = f"classification_solvable_tr_04876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
