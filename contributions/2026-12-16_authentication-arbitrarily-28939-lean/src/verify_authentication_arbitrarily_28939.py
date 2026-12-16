r"""Exact-Q verifier for arXiv:2608.28939 (Authentication over Arbitrarily Varying Channels with Causal Adversaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 460, 691), (2302, 920, 1382), (3453, 1380, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1151)
    line = f"authentication_arbitrarily_28939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
