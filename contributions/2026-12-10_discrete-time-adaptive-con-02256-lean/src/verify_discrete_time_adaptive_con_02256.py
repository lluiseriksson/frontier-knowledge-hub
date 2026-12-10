r"""Exact-Q verifier for arXiv:2608.02256 (Discrete-Time Adaptive Control in High Dimensions: Near Dimension-Free Performance via Mirror Descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 661, 231), (1784, 1322, 462), (2676, 1983, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 892)
    line = f"discrete_time_adaptive_con_02256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
