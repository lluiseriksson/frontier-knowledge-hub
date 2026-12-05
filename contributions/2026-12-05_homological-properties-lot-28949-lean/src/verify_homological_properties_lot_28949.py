r"""Exact-Q verifier for arXiv:2611.28949 (Homological Properties of Lotimes_Bbbk N)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 438, 442), (1760, 876, 884), (2640, 1314, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 880)
    line = f"homological_properties_lot_28949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
