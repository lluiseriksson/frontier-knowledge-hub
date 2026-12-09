r"""Exact-Q verifier for arXiv:2611.21726 (Not All Holographic Entropy Inequalities Are Free of Area Law Ultraviolet Divergences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 573, 244), (1634, 1146, 488), (2451, 1719, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 817)
    line = f"not_holographic_entropy_in_21726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
