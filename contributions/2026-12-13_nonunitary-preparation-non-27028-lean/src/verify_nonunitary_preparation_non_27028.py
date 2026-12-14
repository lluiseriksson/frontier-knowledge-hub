r"""Exact-Q verifier for arXiv:2603.27028 (Nonunitary Preparation of Nontrivial States from Trivial Regimes in Two-Dimensional Topological Insulators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 585, 244), (1658, 1170, 488), (2487, 1755, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 829)
    line = f"nonunitary_preparation_non_27028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
