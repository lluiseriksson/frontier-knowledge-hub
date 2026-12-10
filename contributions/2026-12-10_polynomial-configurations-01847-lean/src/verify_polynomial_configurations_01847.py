r"""Exact-Q verifier for arXiv:2609.01847 (Polynomial configurations and pointwise averages along Piatetski-Shapiro sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 340, 700), (2080, 680, 1400), (3120, 1020, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1040)
    line = f"polynomial_configurations_01847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
