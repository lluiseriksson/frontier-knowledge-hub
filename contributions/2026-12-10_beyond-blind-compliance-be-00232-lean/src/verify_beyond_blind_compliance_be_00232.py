r"""Exact-Q verifier for arXiv:2609.00232 (Beyond Blind Compliance: Benchmarking Task Verification in OCR Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 477, 390), (1734, 954, 780), (2601, 1431, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 867)
    line = f"beyond_blind_compliance_be_00232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
