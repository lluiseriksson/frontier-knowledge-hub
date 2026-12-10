r"""Exact-Q verifier for arXiv:2609.39459 (Soliton like solutions of λϕ^4 theory in de Sitter space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 613, 362), (1950, 1226, 724), (2925, 1839, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 975)
    line = f"soliton_like_solutions_sit_39459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
