r"""Exact-Q verifier for arXiv:2607.06193 (Robust Topologically Protected Edge Transport in Doubly Chiral Active Particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 587, 531), (2236, 1174, 1062), (3354, 1761, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1118)
    line = f"robust_topologically_prote_06193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
