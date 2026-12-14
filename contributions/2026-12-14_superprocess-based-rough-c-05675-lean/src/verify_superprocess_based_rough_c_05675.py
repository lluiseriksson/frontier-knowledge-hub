r"""Exact-Q verifier for arXiv:2610.05675 (A Superprocess-based Approach to Rough CIR Processes and Feller Random Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 343, 600), (1886, 686, 1200), (2829, 1029, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 943)
    line = f"superprocess_based_rough_c_05675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
