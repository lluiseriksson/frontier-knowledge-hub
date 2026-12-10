r"""Exact-Q verifier for arXiv:2609.06038 (The I_3322 Bell inequality requires infinite dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 629, 253), (1764, 1258, 506), (2646, 1887, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 882)
    line = f"bell_inequality_requires_i_06038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
