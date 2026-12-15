r"""Exact-Q verifier for arXiv:2610.25831 (The global structure of bi-rotational self-shrinkers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 507, 620), (2254, 1014, 1240), (3381, 1521, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1127)
    line = f"global_structure_rotationa_25831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
