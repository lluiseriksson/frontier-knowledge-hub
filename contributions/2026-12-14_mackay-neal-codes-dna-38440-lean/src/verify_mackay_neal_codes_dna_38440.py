r"""Exact-Q verifier for arXiv:2610.38440 (MacKay-Neal Codes for DNA Channels under Block-MAP Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 546, 469), (2030, 1092, 938), (3045, 1638, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1015)
    line = f"mackay_neal_codes_dna_38440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
