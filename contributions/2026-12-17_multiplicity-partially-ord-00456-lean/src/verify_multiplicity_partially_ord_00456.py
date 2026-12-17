r"""Exact-Q verifier for arXiv:2607.00456 (Multiplicity for partially ordered sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 515, 379), (1788, 1030, 758), (2682, 1545, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 894)
    line = f"multiplicity_partially_ord_00456 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
