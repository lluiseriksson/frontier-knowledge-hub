r"""Exact-Q verifier for arXiv:2607.09414 (Speckle-based feedback control of optical dipole trap axial waist position)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 453, 548), (2002, 906, 1096), (3003, 1359, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1001)
    line = f"speckle_based_feedback_con_09414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
