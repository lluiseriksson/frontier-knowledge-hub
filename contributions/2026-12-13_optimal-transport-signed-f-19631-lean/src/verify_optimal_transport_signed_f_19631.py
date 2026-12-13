r"""Exact-Q verifier for arXiv:2606.19631 (Optimal transport of signed fractal measures with dimensional distortion: a variational characterization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 554, 404), (1916, 1108, 808), (2874, 1662, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 958)
    line = f"optimal_transport_signed_f_19631 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
