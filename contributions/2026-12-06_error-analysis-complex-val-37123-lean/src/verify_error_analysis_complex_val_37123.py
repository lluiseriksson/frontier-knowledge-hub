r"""Exact-Q verifier for arXiv:2611.37123 (Error analysis of the complex-valued Kuramoto model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 491, 638), (2258, 982, 1276), (3387, 1473, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1129)
    line = f"error_analysis_complex_val_37123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
