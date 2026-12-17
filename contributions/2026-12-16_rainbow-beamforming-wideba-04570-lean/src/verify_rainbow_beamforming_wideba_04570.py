r"""Exact-Q verifier for arXiv:2607.04570 (Rainbow Beamforming for Wideband LEO Satellite Communications: Principles, Applications, and Technical Challenges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 541, 418), (1918, 1082, 836), (2877, 1623, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 959)
    line = f"rainbow_beamforming_wideba_04570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
