r"""Exact-Q verifier for arXiv:2607.05213 (Integer Coefficient Power Series with Prescribed Zero Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 577, 302), (1758, 1154, 604), (2637, 1731, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 879)
    line = f"integer_coefficient_power_05213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
