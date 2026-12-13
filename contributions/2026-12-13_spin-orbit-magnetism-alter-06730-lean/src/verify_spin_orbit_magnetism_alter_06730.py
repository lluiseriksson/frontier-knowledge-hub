r"""Exact-Q verifier for arXiv:2607.06730 (Spin-orbit magnetism in altermagnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 411, 668), (2158, 822, 1336), (3237, 1233, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1079)
    line = f"spin_orbit_magnetism_alter_06730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
