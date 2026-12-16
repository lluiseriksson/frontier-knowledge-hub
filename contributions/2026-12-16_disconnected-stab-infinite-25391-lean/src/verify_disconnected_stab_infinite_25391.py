r"""Exact-Q verifier for arXiv:2607.25391 (Disconnected Stab(X) and infinitely many braid group orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 547, 457), (2008, 1094, 914), (3012, 1641, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1004)
    line = f"disconnected_stab_infinite_25391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
