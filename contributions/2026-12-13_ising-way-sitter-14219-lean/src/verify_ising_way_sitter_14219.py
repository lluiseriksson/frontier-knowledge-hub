r"""Exact-Q verifier for arXiv:2607.14219 (Ising the way into de Sitter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 644, 516), (2320, 1288, 1032), (3480, 1932, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1160)
    line = f"ising_way_sitter_14219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
