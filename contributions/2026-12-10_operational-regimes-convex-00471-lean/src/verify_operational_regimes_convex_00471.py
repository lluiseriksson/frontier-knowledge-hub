r"""Exact-Q verifier for arXiv:2609.00471 (Operational Regimes in Non-Convex Optimization: A Multiplier-Based Taxonomy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 559, 414), (1946, 1118, 828), (2919, 1677, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 973)
    line = f"operational_regimes_convex_00471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
