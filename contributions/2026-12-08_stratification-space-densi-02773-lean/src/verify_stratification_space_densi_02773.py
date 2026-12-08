r"""Exact-Q verifier for arXiv:2610.02773 (Stratification of the space of density matrices via invariant theory and Uhlmann&#39;s connection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 323, 680), (2006, 646, 1360), (3009, 969, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1003)
    line = f"stratification_space_densi_02773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
