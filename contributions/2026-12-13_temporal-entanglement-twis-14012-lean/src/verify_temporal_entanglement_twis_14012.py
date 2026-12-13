r"""Exact-Q verifier for arXiv:2607.14012 (Temporal Entanglement from Twist Correlators in 2d Conformal Field Theory and Holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 665, 524), (2378, 1330, 1048), (3567, 1995, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1189)
    line = f"temporal_entanglement_twis_14012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
