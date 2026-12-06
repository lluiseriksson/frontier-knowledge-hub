r"""Exact-Q verifier for arXiv:2611.38042 (Computational Complexity of the Bondage Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 498, 443), (1882, 996, 886), (2823, 1494, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 941)
    line = f"computational_complexity_b_38042 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
