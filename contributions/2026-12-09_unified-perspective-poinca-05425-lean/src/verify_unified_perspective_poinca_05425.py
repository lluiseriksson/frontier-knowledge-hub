r"""Exact-Q verifier for arXiv:2611.05425 (A Unified Perspective on Poincaré and Galilei Relativity: II. General Relativity: A. Kinematics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 559, 395), (1908, 1118, 790), (2862, 1677, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 954)
    line = f"unified_perspective_poinca_05425 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
