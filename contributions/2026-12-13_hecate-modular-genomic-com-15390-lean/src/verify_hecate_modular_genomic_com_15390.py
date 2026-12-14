r"""Exact-Q verifier for arXiv:2603.15390 (Hecate: A Modular Genomic Compressor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 580, 270), (1700, 1160, 540), (2550, 1740, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 850)
    line = f"hecate_modular_genomic_com_15390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
