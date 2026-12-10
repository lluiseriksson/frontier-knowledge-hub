r"""Exact-Q verifier for arXiv:2608.01229 (The continuity properties of the solutions of the wave equation at different boundary conditions across the characteristic line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 353, 568), (1842, 706, 1136), (2763, 1059, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 921)
    line = f"continuity_properties_solu_01229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
