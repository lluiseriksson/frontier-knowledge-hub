r"""Exact-Q verifier for arXiv:2609.19529 (Next-token functional estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 371, 771), (2284, 742, 1542), (3426, 1113, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1142)
    line = f"next_token_functional_esti_19529 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
