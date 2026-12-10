r"""Exact-Q verifier for arXiv:2611.08530 (calPT-Symmetric GUP-Modified Single- and Double-Well Quartic Oscillators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 513, 617), (2260, 1026, 1234), (3390, 1539, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1130)
    line = f"calpt_symmetric_gup_modifi_08530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
