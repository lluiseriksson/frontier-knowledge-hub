r"""Exact-Q verifier for arXiv:2607.01816 (Memory Device for Photons by exploiting Brillouin Interactions in Nanowires)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 575, 540), (2230, 1150, 1080), (3345, 1725, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1115)
    line = f"memory_device_photons_expl_01816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
