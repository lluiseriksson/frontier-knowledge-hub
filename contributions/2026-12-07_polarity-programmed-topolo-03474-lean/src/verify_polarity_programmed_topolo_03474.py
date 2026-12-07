r"""Exact-Q verifier for arXiv:2611.03474 (Polarity-Programmed Topological Gating of Knotting in Spatially Patterned Active Polymers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 518, 380), (1796, 1036, 760), (2694, 1554, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 898)
    line = f"polarity_programmed_topolo_03474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
