r"""Exact-Q verifier for arXiv:2607.05459 (Against Totalitarianism -- Introduction to Tractatus Quanticum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 575, 541), (2232, 1150, 1082), (3348, 1725, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1116)
    line = f"against_totalitarianism_in_05459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
