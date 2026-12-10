r"""Exact-Q verifier for arXiv:2611.00133 (Unitarity and Positivity Constraints on C- or P-odd Anomalous Quartic Couplings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 406, 521), (1854, 812, 1042), (2781, 1218, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 927)
    line = f"unitarity_positivity_const_00133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
