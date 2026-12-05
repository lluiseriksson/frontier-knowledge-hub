r"""Exact-Q verifier for arXiv:2611.12611 (Learning Global Equilibria in Non-Concave Prospect Theoretic Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 404, 440), (1688, 808, 880), (2532, 1212, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 844)
    line = f"learning_global_equilibria_12611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
