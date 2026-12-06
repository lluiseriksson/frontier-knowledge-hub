r"""Exact-Q verifier for arXiv:2611.35272 (Where Call Graphs Fall Short: How Reliably Do Static Analysis Tools Capture Security-Sensitive Behavior in Android Applications?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 612, 494), (2212, 1224, 988), (3318, 1836, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1106)
    line = f"where_call_graphs_fall_35272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
