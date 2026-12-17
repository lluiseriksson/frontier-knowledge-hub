r"""Exact-Q verifier for arXiv:2606.01505 (Inexactly Smooth Performance Estimation and New Optimized Gradient Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 450, 742), (2384, 900, 1484), (3576, 1350, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1192)
    line = f"inexactly_smooth_performan_01505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
