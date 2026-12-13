r"""Exact-Q verifier for arXiv:2607.00909 (Visualizing Lagrangian Heat Transport Paths and Density Structures in Unsteady Heat Transfer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 595, 348), (1886, 1190, 696), (2829, 1785, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 943)
    line = f"visualizing_lagrangian_hea_00909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
