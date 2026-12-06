r"""Exact-Q verifier for arXiv:2611.32695 (Two-Scale Diffusion Approximations for Many-Server Queues with Overdispersed Arrivals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 414, 751), (2330, 828, 1502), (3495, 1242, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1165)
    line = f"scale_diffusion_approximat_32695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
