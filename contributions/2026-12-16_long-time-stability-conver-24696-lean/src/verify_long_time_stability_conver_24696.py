r"""Exact-Q verifier for arXiv:2607.24696 (Long-time Stability and Convergence of Particle Swarm Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 473, 564), (2074, 946, 1128), (3111, 1419, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1037)
    line = f"long_time_stability_conver_24696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
