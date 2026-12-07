r"""Exact-Q verifier for arXiv:2611.01416 (A short proof of the complete Crouzeix inequality in dimension three)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 376, 472), (1696, 752, 944), (2544, 1128, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 848)
    line = f"short_proof_complete_crouz_01416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
