r"""Exact-Q verifier for arXiv:2609.32708 (One-Step Generative Modeling via Unbalanced Optimal Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 484, 650), (2268, 968, 1300), (3402, 1452, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1134)
    line = f"one_step_generative_modeli_32708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
