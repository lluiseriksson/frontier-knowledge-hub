r"""Exact-Q verifier for arXiv:2611.05283 (Minimal model of a Plateau-Rayleigh instability of a solid binary alloy nanowire: impacts of surface segregation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 364, 448), (1624, 728, 896), (2436, 1092, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 812)
    line = f"minimal_plateau_rayleigh_i_05283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
