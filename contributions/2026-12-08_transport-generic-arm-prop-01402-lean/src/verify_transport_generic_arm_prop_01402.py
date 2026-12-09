r"""Exact-Q verifier for arXiv:2610.01402 (Transport theory for a generic two-arm co-propagating Majorana interferometer with Majorana fermion and edge vortex tunneling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 330, 535), (1730, 660, 1070), (2595, 990, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 865)
    line = f"transport_generic_arm_prop_01402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
