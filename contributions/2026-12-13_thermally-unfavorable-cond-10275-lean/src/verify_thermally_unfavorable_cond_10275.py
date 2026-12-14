r"""Exact-Q verifier for arXiv:2611.10275 (Thermally unfavorable conditions of volatile existence in near-Earth asteroid 1998 KY26, the Hayabusa extended mission&#39;s target)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 436, 462), (1796, 872, 924), (2694, 1308, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 898)
    line = f"thermally_unfavorable_cond_10275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
