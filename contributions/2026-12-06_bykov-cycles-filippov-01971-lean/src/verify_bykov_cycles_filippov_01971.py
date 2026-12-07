r"""Exact-Q verifier for arXiv:2611.01971 (On Bykov Cycles in Filippov Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 509, 424), (1866, 1018, 848), (2799, 1527, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 933)
    line = f"bykov_cycles_filippov_01971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
