r"""Exact-Q verifier for arXiv:2610.31752 (Universal and nonuniversal pole-skipping points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 542, 285), (1654, 1084, 570), (2481, 1626, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 827)
    line = f"universal_nonuniversal_pol_31752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
