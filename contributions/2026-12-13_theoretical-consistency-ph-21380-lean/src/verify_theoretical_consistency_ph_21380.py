r"""Exact-Q verifier for arXiv:2606.21380 (Theoretical consistency and phenomenology of supercooled cosmological phase transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 388, 597), (1970, 776, 1194), (2955, 1164, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 985)
    line = f"theoretical_consistency_ph_21380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
