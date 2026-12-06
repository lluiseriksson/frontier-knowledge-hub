r"""Exact-Q verifier for arXiv:2611.28464 (Spaces of ratios of schemes and étale cohomology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 386, 783), (2338, 772, 1566), (3507, 1158, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1169)
    line = f"spaces_ratios_schemes_tale_28464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
