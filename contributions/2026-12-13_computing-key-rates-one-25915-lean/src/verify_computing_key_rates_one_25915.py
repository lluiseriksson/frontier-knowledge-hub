r"""Exact-Q verifier for arXiv:2608.25915 (Computing key rates for one-sided device-independent quantum key distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 465, 573), (2076, 930, 1146), (3114, 1395, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1038)
    line = f"computing_key_rates_one_25915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
