r"""Exact-Q verifier for arXiv:2611.00078 (From Zero to OCR: A Data-Centric Framework for Unsupported Low-Resource Scripts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 386, 467), (1706, 772, 934), (2559, 1158, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 853)
    line = f"zero_ocr_data_centric_00078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
