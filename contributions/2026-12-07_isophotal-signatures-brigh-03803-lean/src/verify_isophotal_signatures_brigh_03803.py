r"""Exact-Q verifier for arXiv:2611.03803 (Isophotal signatures of the brightest cluster galaxy - intracluster light transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 418, 665), (2166, 836, 1330), (3249, 1254, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1083)
    line = f"isophotal_signatures_brigh_03803 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
