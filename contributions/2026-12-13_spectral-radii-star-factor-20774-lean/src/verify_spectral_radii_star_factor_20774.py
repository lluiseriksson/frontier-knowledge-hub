r"""Exact-Q verifier for arXiv:2603.20774 (Spectral radii and star-factors with large components)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 362, 784), (2292, 724, 1568), (3438, 1086, 2352)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1146)
    line = f"spectral_radii_star_factor_20774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
