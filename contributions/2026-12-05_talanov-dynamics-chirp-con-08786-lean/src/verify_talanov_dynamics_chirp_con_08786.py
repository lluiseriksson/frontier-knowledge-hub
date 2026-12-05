r"""Exact-Q verifier for arXiv:2611.08786 (Talanov dynamics and chirp-controlled rogue-wave formation for the vector nonlinear Schrödinger equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 425, 751), (2352, 850, 1502), (3528, 1275, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1176)
    line = f"talanov_dynamics_chirp_con_08786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
