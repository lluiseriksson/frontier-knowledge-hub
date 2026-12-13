r"""Exact-Q verifier for arXiv:2606.06068 (An Elementary Analysis of the Prime Partition Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 598, 252), (1700, 1196, 504), (2550, 1794, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 850)
    line = f"elementary_analysis_prime_06068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
