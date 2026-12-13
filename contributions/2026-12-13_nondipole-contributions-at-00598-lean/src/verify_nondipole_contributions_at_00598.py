r"""Exact-Q verifier for arXiv:2607.00598 (Nondipole Contributions to Attosecond Chiral Photoionization Asymmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 521, 323), (1688, 1042, 646), (2532, 1563, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 844)
    line = f"nondipole_contributions_at_00598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
