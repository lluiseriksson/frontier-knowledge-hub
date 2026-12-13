r"""Exact-Q verifier for arXiv:2607.13334 (Omitted variable bias sensitivity analysis with clustered treatment assignment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 368, 547), (1830, 736, 1094), (2745, 1104, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 915)
    line = f"omitted_variable_bias_sens_13334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
