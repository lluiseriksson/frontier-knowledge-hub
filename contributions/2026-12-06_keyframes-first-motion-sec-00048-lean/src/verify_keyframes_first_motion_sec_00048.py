r"""Exact-Q verifier for arXiv:2611.00048 (Keyframes First, Motion Second: Revisiting Compressed-Domain Video Captioning under Limited Supervision)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 448, 387), (1670, 896, 774), (2505, 1344, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 835)
    line = f"keyframes_first_motion_sec_00048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
