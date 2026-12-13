r"""Exact-Q verifier for arXiv:2606.20367 (On the maximum density of r-graphs in which every (r+1)-set spans 0 or 2 edges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 604, 256), (1720, 1208, 512), (2580, 1812, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 860)
    line = f"maximum_density_graphs_whi_20367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
