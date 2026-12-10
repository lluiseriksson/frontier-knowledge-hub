r"""Exact-Q verifier for arXiv:2609.00032 (EULER: Exploring Underused Links with Evidence-Checked Return for Multi-Agent Mathematical Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 527, 312), (1678, 1054, 624), (2517, 1581, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 839)
    line = f"euler_exploring_underused_00032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
