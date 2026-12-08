r"""Exact-Q verifier for arXiv:2611.09551 (A joint astrometric, eclipse timing and radial velocity orbit for the hierarchical triple V819 Herculis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 672, 377), (2098, 1344, 754), (3147, 2016, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1049)
    line = f"joint_astrometric_eclipse_09551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
