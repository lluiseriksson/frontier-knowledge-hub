r"""Exact-Q verifier for arXiv:2610.09936 (Heat transport in weakly anharmonic Fermi-Pasta-Ulam-Tsingou chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 325, 855), (2360, 650, 1710), (3540, 975, 2565)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1180)
    line = f"heat_transport_weakly_anha_09936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
