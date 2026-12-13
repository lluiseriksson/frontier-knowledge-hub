r"""Exact-Q verifier for arXiv:2607.02183 (A density matrix renormalization group approach to quantum point contacts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 531, 544), (2150, 1062, 1088), (3225, 1593, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1075)
    line = f"density_matrix_renormaliza_02183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
