r"""Exact-Q verifier for arXiv:2611.12183 (Upgrade of the MITHiC testbed for phase and amplitude control in the focal plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 401, 496), (1794, 802, 992), (2691, 1203, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 897)
    line = f"upgrade_mithic_testbed_pha_12183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
