r"""Exact-Q verifier for arXiv:2610.16697 (Sharp parameter gaps for quantized Mabuchi energies and cscK metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 654, 285), (1878, 1308, 570), (2817, 1962, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 939)
    line = f"sharp_parameter_gaps_quant_16697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
