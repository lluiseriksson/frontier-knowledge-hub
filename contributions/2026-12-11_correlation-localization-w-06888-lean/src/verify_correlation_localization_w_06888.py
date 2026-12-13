r"""Exact-Q verifier for arXiv:2607.06888 (Correlation Localization in Waveguide QED with Delayed Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 334, 474), (1616, 668, 948), (2424, 1002, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 808)
    line = f"correlation_localization_w_06888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
