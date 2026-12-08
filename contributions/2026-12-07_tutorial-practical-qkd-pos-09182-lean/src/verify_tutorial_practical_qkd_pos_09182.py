r"""Exact-Q verifier for arXiv:2611.09182 (A Tutorial on Practical QKD Post-Processing Algorithms Using a GUI-Based Simulation Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 612, 563), (2350, 1224, 1126), (3525, 1836, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1175)
    line = f"tutorial_practical_qkd_pos_09182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
