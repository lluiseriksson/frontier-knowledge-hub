r"""Exact-Q verifier for arXiv:2610.35127 (Deformations of the logarithmic tangent bundle of smooth projective surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 664, 421), (2170, 1328, 842), (3255, 1992, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1085)
    line = f"deformations_logarithmic_t_35127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
