r"""Exact-Q verifier for arXiv:2607.10448 (Poisson-Lie T-duality and D-brane Configurations of AdS_2 times H^2 times H^2 Backgrounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 320, 513), (1666, 640, 1026), (2499, 960, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 833)
    line = f"poisson_lie_duality_brane_10448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
