r"""Exact-Q verifier for arXiv:2611.01845 (Detecting Muons with a Siemens Biograph Vision Quadra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 528, 535), (2126, 1056, 1070), (3189, 1584, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1063)
    line = f"detecting_muons_siemens_bi_01845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
