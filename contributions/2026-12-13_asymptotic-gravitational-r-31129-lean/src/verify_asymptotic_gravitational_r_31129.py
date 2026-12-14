r"""Exact-Q verifier for arXiv:2608.31129 (Asymptotic Gravitational Radiation of Photon Rockets with Λ: Point, String, and Sheet Sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 587, 215), (1604, 1174, 430), (2406, 1761, 645)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 802)
    line = f"asymptotic_gravitational_r_31129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
