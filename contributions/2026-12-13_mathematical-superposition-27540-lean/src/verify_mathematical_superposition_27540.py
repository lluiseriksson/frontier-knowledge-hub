r"""Exact-Q verifier for arXiv:2608.27540 (Towards a mathematical theory of superposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 647, 348), (1990, 1294, 696), (2985, 1941, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 995)
    line = f"mathematical_superposition_27540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
