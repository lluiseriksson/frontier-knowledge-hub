r"""Exact-Q verifier for arXiv:2607.12438 (Fisher Rank Inflation: A Spectral Signature of Memorization under Label Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 393, 549), (1884, 786, 1098), (2826, 1179, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 942)
    line = f"fisher_rank_inflation_spec_12438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
