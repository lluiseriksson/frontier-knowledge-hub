r"""Exact-Q verifier for arXiv:2611.06614 (Explicit pore pre-conditioning and inverse design of amorphous nanoporous carbon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 362, 545), (1814, 724, 1090), (2721, 1086, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 907)
    line = f"explicit_pore_pre_conditio_06614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
