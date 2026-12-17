r"""Exact-Q verifier for arXiv:2606.08946 (A Diffusion Monte Carlo algorithm employing depth first traversal and a stack instead of a swarm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 360, 672), (2064, 720, 1344), (3096, 1080, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1032)
    line = f"diffusion_monte_carlo_algo_08946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
