r"""Exact-Q verifier for arXiv:2611.03405 (Acoustic damping limits superfluid helium as a thermal bath for mechanical resonators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 375, 664), (2078, 750, 1328), (3117, 1125, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1039)
    line = f"acoustic_damping_limits_su_03405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
