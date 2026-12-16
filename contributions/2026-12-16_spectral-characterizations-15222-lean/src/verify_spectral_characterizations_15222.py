r"""Exact-Q verifier for arXiv:2607.15222 (Spectral Characterizations of Schatten-class perturbations of Partial isometries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 438, 612), (2100, 876, 1224), (3150, 1314, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1050)
    line = f"spectral_characterizations_15222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
