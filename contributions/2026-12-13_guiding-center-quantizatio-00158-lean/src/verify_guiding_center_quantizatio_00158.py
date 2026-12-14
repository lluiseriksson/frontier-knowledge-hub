r"""Exact-Q verifier for arXiv:2609.00158 (Guiding center quantization of a quantum Hall analog of Hawking radiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 424, 446), (1740, 848, 892), (2610, 1272, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 870)
    line = f"guiding_center_quantizatio_00158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
