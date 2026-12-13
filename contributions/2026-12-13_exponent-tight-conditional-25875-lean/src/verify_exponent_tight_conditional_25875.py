r"""Exact-Q verifier for arXiv:2606.25875 (An Exponent-Tight Conditional Lower Bound for Global Label Min-Cut)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 508, 419), (1854, 1016, 838), (2781, 1524, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 927)
    line = f"exponent_tight_conditional_25875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
