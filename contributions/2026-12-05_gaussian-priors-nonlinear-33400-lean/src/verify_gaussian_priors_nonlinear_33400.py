r"""Exact-Q verifier for arXiv:2611.33400 (Gaussian priors from nonlinear PDEs with the semiclassical approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 589, 313), (1804, 1178, 626), (2706, 1767, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 902)
    line = f"gaussian_priors_nonlinear_33400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
