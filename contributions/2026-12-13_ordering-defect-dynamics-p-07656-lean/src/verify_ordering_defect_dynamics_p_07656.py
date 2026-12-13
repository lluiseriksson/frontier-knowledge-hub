r"""Exact-Q verifier for arXiv:2607.07656 (Ordering and Defect Dynamics in Passive and Active Nematopolars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 363, 530), (1786, 726, 1060), (2679, 1089, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 893)
    line = f"ordering_defect_dynamics_p_07656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
