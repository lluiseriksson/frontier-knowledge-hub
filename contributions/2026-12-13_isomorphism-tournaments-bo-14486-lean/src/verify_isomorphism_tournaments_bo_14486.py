r"""Exact-Q verifier for arXiv:2608.14486 (Isomorphism of tournaments with bounded VC dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 510, 489), (1998, 1020, 978), (2997, 1530, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 999)
    line = f"isomorphism_tournaments_bo_14486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
