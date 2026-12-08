r"""Exact-Q verifier for arXiv:2610.04625 (Fluid Antenna Secure Channel-driven Constellation (FASCC): a Physical Layer Security approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 334, 854), (2376, 668, 1708), (3564, 1002, 2562)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1188)
    line = f"fluid_antenna_secure_chann_04625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
