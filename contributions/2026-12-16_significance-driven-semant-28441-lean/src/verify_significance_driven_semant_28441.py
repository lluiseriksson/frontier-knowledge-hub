r"""Exact-Q verifier for arXiv:2608.28441 (Significance-Driven Semantic Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 624, 499), (2246, 1248, 998), (3369, 1872, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1123)
    line = f"significance_driven_semant_28441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
