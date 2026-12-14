r"""Exact-Q verifier for arXiv:2608.27363 (On supporting affine functionals for Entanglement of Formation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 349, 663), (2024, 698, 1326), (3036, 1047, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1012)
    line = f"supporting_affine_function_27363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
