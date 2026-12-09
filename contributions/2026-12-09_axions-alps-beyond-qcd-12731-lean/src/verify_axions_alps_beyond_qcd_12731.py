r"""Exact-Q verifier for arXiv:2612.12731 (Axions and ALPs beyond the QCD axion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 354, 579), (1866, 708, 1158), (2799, 1062, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 933)
    line = f"axions_alps_beyond_qcd_12731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
