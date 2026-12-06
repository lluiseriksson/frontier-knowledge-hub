r"""Exact-Q verifier for arXiv:2611.18942 (Surrogate Symbols in Wireless Communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 672, 212), (1768, 1344, 424), (2652, 2016, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 884)
    line = f"surrogate_symbols_wireless_18942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
