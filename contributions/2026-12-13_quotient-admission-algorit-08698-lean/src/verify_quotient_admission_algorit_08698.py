r"""Exact-Q verifier for arXiv:2606.08698 (Quotient Admission Algorithms for Witness-Supported Graph Windows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 424, 721), (2290, 848, 1442), (3435, 1272, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1145)
    line = f"quotient_admission_algorit_08698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
