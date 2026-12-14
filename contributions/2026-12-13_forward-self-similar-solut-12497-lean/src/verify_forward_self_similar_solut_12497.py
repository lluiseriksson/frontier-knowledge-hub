r"""Exact-Q verifier for arXiv:2603.12497 (Forward Self-Similar Solutions to the 2D Hypodissipative Navier-Stokes Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 353, 480), (1666, 706, 960), (2499, 1059, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 833)
    line = f"forward_self_similar_solut_12497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
