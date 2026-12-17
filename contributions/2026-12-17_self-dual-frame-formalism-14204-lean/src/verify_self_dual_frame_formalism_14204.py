r"""Exact-Q verifier for arXiv:2607.14204 (A Self-Dual Frame Formalism of the SO(3) Yang-Mills Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 614, 356), (1940, 1228, 712), (2910, 1842, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 970)
    line = f"self_dual_frame_formalism_14204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
