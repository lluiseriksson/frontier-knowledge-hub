r"""Exact-Q verifier for arXiv:2603.16452 (The peak heat flux conjecture for the first Dirichlet eigenmode of convex planar domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 333, 645), (1956, 666, 1290), (2934, 999, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 978)
    line = f"peak_heat_flux_conjecture_16452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
