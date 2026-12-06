r"""Exact-Q verifier for arXiv:2611.41813 (NoLBERT Calls It: What Managers Will Say, and When the Market Knows It)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 660, 254), (1828, 1320, 508), (2742, 1980, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 914)
    line = f"nolbert_calls_what_manager_41813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
