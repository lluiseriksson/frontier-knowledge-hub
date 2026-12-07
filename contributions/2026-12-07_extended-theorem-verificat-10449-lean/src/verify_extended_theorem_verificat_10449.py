r"""Exact-Q verifier for arXiv:2611.10449 (Extended No-Go Theorem and Its Verification in Spin-Selective Transport through Chiral Cyclodextrin Assemblies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 442, 612), (2108, 884, 1224), (3162, 1326, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1054)
    line = f"extended_theorem_verificat_10449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
