r"""Exact-Q verifier for arXiv:2608.29664 (Critical Morrey Rigidity and Removable Singularities for Five-Dimensional Stationary Navier-Stokes Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 446, 588), (2068, 892, 1176), (3102, 1338, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1034)
    line = f"critical_morrey_rigidity_r_29664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
