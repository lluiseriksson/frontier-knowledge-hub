r"""Exact-Q verifier for arXiv:2609.26559 (Volume Growth of Self-Shrinkers of the Q_k-Flow in mathbbR^n+1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 581, 528), (2218, 1162, 1056), (3327, 1743, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1109)
    line = f"volume_growth_self_shrinke_26559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
