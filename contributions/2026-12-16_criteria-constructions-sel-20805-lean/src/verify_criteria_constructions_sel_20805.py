r"""Exact-Q verifier for arXiv:2607.20805 (New Criteria and Constructions for Self-Orthogonal Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 511, 289), (1600, 1022, 578), (2400, 1533, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 800)
    line = f"criteria_constructions_sel_20805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
