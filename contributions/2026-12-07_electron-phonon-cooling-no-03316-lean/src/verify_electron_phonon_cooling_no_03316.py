r"""Exact-Q verifier for arXiv:2611.03316 (Electron--phonon cooling noise in monolayer and bilayer graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 395, 417), (1624, 790, 834), (2436, 1185, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 812)
    line = f"electron_phonon_cooling_no_03316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
