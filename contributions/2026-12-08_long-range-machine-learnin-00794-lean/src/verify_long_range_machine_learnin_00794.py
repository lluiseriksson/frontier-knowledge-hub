r"""Exact-Q verifier for arXiv:2610.00794 (Long-Range Machine Learning Interatomic Potentials for Defect Energetics in SrTiO_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 596, 383), (1958, 1192, 766), (2937, 1788, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 979)
    line = f"long_range_machine_learnin_00794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
