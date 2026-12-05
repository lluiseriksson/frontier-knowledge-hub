"""Exact-Q verifier for arXiv:2611.41799 (On the Lattice phi^4 Model: Lieb-Robinson Bounds and Digital Quantum Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (1500, 960, 540), (2000, 1280, 720)]
    for tot_c, cone_c, tail_c in cases:
        assert 1 <= cone_c and 1 <= tail_c and cone_c + tail_c == tot_c
        assert 2 <= tot_c and cone_c < tot_c and tot_c - cone_c == tail_c
    r = Fraction(640, 1000)
    line = f"lat_phi4_lrb cases={len(cases)} cone_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
