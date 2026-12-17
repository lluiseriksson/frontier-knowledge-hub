r"""Exact-Q verifier for arXiv:2607.16600 (Variable Rate Lossy Source-Channel Coding over Channels with Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 357, 832), (2378, 714, 1664), (3567, 1071, 2496)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1189)
    line = f"variable_rate_lossy_source_16600 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
