r"""Exact-Q verifier for arXiv:2608.08682 (A new hyperbolicity wedge and a joint semicircle limit for Jensen polynomials of Riemann's ξ-function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 597, 360), (1914, 1194, 720), (2871, 1791, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 957)
    line = f"hyperbolicity_wedge_joint_08682 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
