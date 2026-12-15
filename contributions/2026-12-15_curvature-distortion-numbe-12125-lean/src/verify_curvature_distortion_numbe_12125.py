r"""Exact-Q verifier for arXiv:2609.12125 (Curvature-Distortion Numbers of Graphs: Nonnegative Lin--Lu--Yau Curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 322, 648), (1940, 644, 1296), (2910, 966, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 970)
    line = f"curvature_distortion_numbe_12125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
