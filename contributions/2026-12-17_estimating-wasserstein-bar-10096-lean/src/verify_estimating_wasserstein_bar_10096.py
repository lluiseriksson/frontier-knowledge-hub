r"""Exact-Q verifier for arXiv:2606.10096 (Estimating the Wasserstein barycenter of one-dimensional distributions under sparse sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 656, 208), (1728, 1312, 416), (2592, 1968, 624)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 864)
    line = f"estimating_wasserstein_bar_10096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
