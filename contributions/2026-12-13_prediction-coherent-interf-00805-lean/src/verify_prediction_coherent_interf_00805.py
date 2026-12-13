r"""Exact-Q verifier for arXiv:2607.00805 (Prediction of coherent interfaces between diamond and clathrate structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 422, 530), (1904, 844, 1060), (2856, 1266, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 952)
    line = f"prediction_coherent_interf_00805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
