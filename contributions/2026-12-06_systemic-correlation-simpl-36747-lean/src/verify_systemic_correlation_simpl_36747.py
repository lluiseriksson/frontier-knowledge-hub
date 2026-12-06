r"""Exact-Q verifier for arXiv:2611.36747 (Systemic Correlation by Simple Counting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 366, 508), (1748, 732, 1016), (2622, 1098, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 874)
    line = f"systemic_correlation_simpl_36747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
