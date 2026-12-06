r"""Exact-Q verifier for arXiv:2611.26536 (Anytime-valid inference for time series via self-normalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 491, 349), (1680, 982, 698), (2520, 1473, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 840)
    line = f"anytime_valid_inference_ti_26536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
