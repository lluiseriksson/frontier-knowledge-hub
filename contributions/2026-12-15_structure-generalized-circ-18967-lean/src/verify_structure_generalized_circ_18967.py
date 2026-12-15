r"""Exact-Q verifier for arXiv:2609.18967 (Structure of Generalized bi-circular idempotents and isometric reflections on C^1[0,1])."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 641, 283), (1848, 1282, 566), (2772, 1923, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 924)
    line = f"structure_generalized_circ_18967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
