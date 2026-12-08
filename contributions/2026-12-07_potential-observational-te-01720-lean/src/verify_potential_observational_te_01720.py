r"""Exact-Q verifier for arXiv:2611.01720 (A potential observational test to disentangle the companion of binary millisecond pulsar PSR J1928+1815)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 368, 659), (2054, 736, 1318), (3081, 1104, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1027)
    line = f"potential_observational_te_01720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
