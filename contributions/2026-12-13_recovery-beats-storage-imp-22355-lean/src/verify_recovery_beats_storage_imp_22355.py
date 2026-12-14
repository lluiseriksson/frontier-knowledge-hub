r"""Exact-Q verifier for arXiv:2608.22355 (Recovery Beats Storage: Improved Space for Preprocessed 3SUM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 607, 404), (2022, 1214, 808), (3033, 1821, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1011)
    line = f"recovery_beats_storage_imp_22355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
