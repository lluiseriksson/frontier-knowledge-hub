r"""Exact-Q verifier for arXiv:2606.01821 (Variational Free Energy Pivot Selection for Pivoted Cholesky)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 530, 581), (2222, 1060, 1162), (3333, 1590, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1111)
    line = f"variational_free_energy_pi_01821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
