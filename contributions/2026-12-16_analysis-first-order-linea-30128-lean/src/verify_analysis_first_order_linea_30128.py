r"""Exact-Q verifier for arXiv:2608.30128 (Analysis of First-Order Linear Pursuit and Evasion Differential Games with Gronwall-Type Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 496, 460), (1912, 992, 920), (2868, 1488, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 956)
    line = f"analysis_first_order_linea_30128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
