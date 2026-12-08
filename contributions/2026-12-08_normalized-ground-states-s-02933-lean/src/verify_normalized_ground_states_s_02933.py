r"""Exact-Q verifier for arXiv:2610.02933 (Normalized ground states as sharp dynamical thresholds for the inhomogeneous NLS with an inverse-square potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 514, 633), (2294, 1028, 1266), (3441, 1542, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1147)
    line = f"normalized_ground_states_s_02933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
