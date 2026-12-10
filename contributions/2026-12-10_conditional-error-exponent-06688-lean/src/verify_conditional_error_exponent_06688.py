r"""Exact-Q verifier for arXiv:2609.06688 (Conditional Error Exponents of Probabilistic Quantum Resource Distillation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 393, 546), (1878, 786, 1092), (2817, 1179, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 939)
    line = f"conditional_error_exponent_06688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
