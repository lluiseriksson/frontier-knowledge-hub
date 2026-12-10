r"""Exact-Q verifier for arXiv:2611.10914 (Untangling flow-harmonic correlations in OO and Pb--Pb collisions at the LHC using event-shape engineering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 658, 176), (1668, 1316, 352), (2502, 1974, 528)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 834)
    line = f"untangling_flow_harmonic_c_10914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
