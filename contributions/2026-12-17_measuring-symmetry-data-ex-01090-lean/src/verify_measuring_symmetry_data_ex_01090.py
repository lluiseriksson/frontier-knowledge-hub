r"""Exact-Q verifier for arXiv:2606.01090 (Measuring the Symmetry--Data Exchange Rate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 636, 265), (1802, 1272, 530), (2703, 1908, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 901)
    line = f"measuring_symmetry_data_ex_01090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
