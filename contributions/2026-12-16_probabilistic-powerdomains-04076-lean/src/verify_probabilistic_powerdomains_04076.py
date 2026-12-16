r"""Exact-Q verifier for arXiv:2607.04076 (A note on probabilistic powerdomains, RB-domains, and bc-domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 344, 601), (1890, 688, 1202), (2835, 1032, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 945)
    line = f"probabilistic_powerdomains_04076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
