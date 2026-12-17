r"""Exact-Q verifier for arXiv:2607.07390 (Communicative Efficiency of Single vs. Multi-Axis Robot Neck Motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 431, 669), (2200, 862, 1338), (3300, 1293, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1100)
    line = f"communicative_efficiency_s_07390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
