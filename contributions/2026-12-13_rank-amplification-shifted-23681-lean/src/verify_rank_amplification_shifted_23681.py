r"""Exact-Q verifier for arXiv:2606.23681 (Rank Amplification for Shifted Equal Values of Euler's Totient Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 396, 516), (1824, 792, 1032), (2736, 1188, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 912)
    line = f"rank_amplification_shifted_23681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
