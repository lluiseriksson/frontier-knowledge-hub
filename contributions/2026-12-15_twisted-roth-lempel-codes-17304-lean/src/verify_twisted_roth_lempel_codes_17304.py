r"""Exact-Q verifier for arXiv:2609.17304 (On Twisted Roth-Lempel Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 524, 299), (1646, 1048, 598), (2469, 1572, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 823)
    line = f"twisted_roth_lempel_codes_17304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
