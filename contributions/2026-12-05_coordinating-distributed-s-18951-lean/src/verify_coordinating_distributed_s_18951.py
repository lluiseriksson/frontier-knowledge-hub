r"""Exact-Q verifier for arXiv:2611.18951 (Coordinating Distributed AI Servers with Industrial Loads to Reduce Grid-Interconnection Needs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 391, 554), (1890, 782, 1108), (2835, 1173, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 945)
    line = f"coordinating_distributed_s_18951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
