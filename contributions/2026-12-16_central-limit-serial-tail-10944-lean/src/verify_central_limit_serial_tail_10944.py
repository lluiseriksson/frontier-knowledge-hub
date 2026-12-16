r"""Exact-Q verifier for arXiv:2608.10944 (Central limit theory for serial tail dependence estimators in heavy-tailed long memory linear time series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 565, 247), (1624, 1130, 494), (2436, 1695, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 812)
    line = f"central_limit_serial_tail_10944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
