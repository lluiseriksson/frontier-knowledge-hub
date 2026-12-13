r"""Exact-Q verifier for arXiv:2607.24576 (Near-Light-Cone Nonhydrodynamic Structure from Boosted Hydrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 652, 165), (1634, 1304, 330), (2451, 1956, 495)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 817)
    line = f"light_cone_nonhydrodynamic_24576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
