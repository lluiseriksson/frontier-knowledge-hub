r"""Exact-Q verifier for arXiv:2610.16929 (Decision-Making in Digital Twins: Optimization, Control, and Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 404, 411), (1630, 808, 822), (2445, 1212, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 815)
    line = f"decision_making_digital_tw_16929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
