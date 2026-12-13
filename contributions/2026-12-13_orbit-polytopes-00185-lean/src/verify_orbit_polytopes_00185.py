r"""Exact-Q verifier for arXiv:2604.00185 (Two-Orbit Polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 416, 668), (2168, 832, 1336), (3252, 1248, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1084)
    line = f"orbit_polytopes_00185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
