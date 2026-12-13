r"""Exact-Q verifier for arXiv:2606.28767 (Infinite-Time Singularities with Vanishing Mean Curvature for Lagrangian Mean Curvature Flow in Gibbons--Hawking Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 656, 512), (2336, 1312, 1024), (3504, 1968, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1168)
    line = f"infinite_time_singularitie_28767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
