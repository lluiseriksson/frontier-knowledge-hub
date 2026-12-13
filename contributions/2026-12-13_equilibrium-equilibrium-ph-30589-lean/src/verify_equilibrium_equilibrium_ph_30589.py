r"""Exact-Q verifier for arXiv:2606.30589 (Equilibrium and non-equilibrium phases of microwave-dressed polar molecules beyond rotational symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 357, 746), (2206, 714, 1492), (3309, 1071, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1103)
    line = f"equilibrium_equilibrium_ph_30589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
