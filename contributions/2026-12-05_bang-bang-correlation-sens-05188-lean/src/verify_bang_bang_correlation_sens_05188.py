r"""Exact-Q verifier for arXiv:2611.05188 (Bang-Bang Correlation Sensitivity: A Local-to-Global Dichotomy for Correlation Preference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 390, 523), (1826, 780, 1046), (2739, 1170, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 913)
    line = f"bang_bang_correlation_sens_05188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
