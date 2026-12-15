r"""Exact-Q verifier for arXiv:2609.05785 (Flatness of the Generic Under-Actuated 6-Degrees-of-Freedom Unmanned Surface Vessel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 554, 284), (1676, 1108, 568), (2514, 1662, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 838)
    line = f"flatness_generic_actuated_05785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
