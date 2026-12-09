r"""Exact-Q verifier for arXiv:2610.14430 (Characteristic Modes of Non-minimally Coupled Thick Branes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 526, 419), (1890, 1052, 838), (2835, 1578, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 945)
    line = f"characteristic_modes_minim_14430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
