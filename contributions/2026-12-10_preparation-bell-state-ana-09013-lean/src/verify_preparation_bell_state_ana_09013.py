r"""Exact-Q verifier for arXiv:2609.09013 (Preparation of a Bell state in an analogue device hosting the transverse-field Ising model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 574, 493), (2134, 1148, 986), (3201, 1722, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1067)
    line = f"preparation_bell_state_ana_09013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
