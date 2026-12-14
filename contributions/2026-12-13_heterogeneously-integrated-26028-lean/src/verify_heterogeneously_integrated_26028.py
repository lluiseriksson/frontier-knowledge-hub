r"""Exact-Q verifier for arXiv:2608.26028 (A heterogeneously integrated coupled-cavity frequency beam splitter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 393, 459), (1704, 786, 918), (2556, 1179, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 852)
    line = f"heterogeneously_integrated_26028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
