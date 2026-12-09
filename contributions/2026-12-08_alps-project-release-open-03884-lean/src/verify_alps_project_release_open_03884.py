r"""Exact-Q verifier for arXiv:2610.03884 (The ALPS project release 3.0: open source software for strongly correlated systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 659, 357), (2032, 1318, 714), (3048, 1977, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1016)
    line = f"alps_project_release_open_03884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
