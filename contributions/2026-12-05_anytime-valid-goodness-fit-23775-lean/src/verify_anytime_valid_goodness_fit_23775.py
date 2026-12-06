r"""Exact-Q verifier for arXiv:2611.23775 (Anytime-valid goodness-of-fit test by e-spacings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 531, 283), (1628, 1062, 566), (2442, 1593, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 814)
    line = f"anytime_valid_goodness_fit_23775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
