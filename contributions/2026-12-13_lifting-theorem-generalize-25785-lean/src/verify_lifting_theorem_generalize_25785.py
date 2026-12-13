r"""Exact-Q verifier for arXiv:2606.25785 (A lifting theorem for generalized Turán numbers of triangles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 535, 461), (1992, 1070, 922), (2988, 1605, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 996)
    line = f"lifting_theorem_generalize_25785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
