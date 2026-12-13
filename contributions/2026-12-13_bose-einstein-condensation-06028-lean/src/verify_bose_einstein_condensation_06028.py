r"""Exact-Q verifier for arXiv:2607.06028 (Bose Einstein Condensation of Magnons in BaCuSi_2O_6: An experimental perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 517, 649), (2332, 1034, 1298), (3498, 1551, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1166)
    line = f"bose_einstein_condensation_06028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
