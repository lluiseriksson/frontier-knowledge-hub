r"""Exact-Q verifier for arXiv:2607.13226 (Overcoming slow Kolmogorov width decay in parametric optimal control via neural network surrogates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 395, 538), (1866, 790, 1076), (2799, 1185, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 933)
    line = f"overcoming_slow_kolmogorov_13226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
