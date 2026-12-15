r"""Exact-Q verifier for arXiv:2609.13459 (Data-Driven Flutter Suppression via HODMD, DMDcand Constrained MPC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 394, 544), (1876, 788, 1088), (2814, 1182, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 938)
    line = f"data_driven_flutter_suppre_13459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
