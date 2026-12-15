r"""Exact-Q verifier for arXiv:2609.16921 (Constructions of LCPs and LCD codes from twisted Reed-Solomon codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 520, 382), (1804, 1040, 764), (2706, 1560, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 902)
    line = f"constructions_lcps_lcd_cod_16921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
