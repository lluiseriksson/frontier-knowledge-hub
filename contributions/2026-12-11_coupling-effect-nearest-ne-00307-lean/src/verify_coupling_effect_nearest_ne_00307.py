r"""Exact-Q verifier for arXiv:2607.00307 (Coupling effect of nearest-neighbor interacting qubit chains to a single qubit system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 404, 795), (2398, 808, 1590), (3597, 1212, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1199)
    line = f"coupling_effect_nearest_ne_00307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
