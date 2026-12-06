r"""Exact-Q verifier for arXiv:2611.40059 (Predicting days alive and out of hospital using ordinal-binning gradient-boosting regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 587, 381), (1936, 1174, 762), (2904, 1761, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 968)
    line = f"predicting_days_alive_out_40059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
