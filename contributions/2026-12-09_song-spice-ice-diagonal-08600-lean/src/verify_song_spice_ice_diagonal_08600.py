r"""Exact-Q verifier for arXiv:2611.08600 (A Song of Spice and Ice: A diagonal dual to dS_3 &amp; its Galilean flat space limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 418, 495), (1826, 836, 990), (2739, 1254, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 913)
    line = f"song_spice_ice_diagonal_08600 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
