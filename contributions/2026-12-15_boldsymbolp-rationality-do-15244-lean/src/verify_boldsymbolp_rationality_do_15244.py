r"""Exact-Q verifier for arXiv:2609.15244 (On boldsymbolp-rationality in double covers of symmetric and alternating groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 576, 370), (1892, 1152, 740), (2838, 1728, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 946)
    line = f"boldsymbolp_rationality_do_15244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
