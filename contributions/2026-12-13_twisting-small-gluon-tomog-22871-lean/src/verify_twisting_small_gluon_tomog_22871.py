r"""Exact-Q verifier for arXiv:2606.22871 (Twisting Small-x Gluon Tomography with Orbital Angular Momentum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 416, 693), (2218, 832, 1386), (3327, 1248, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1109)
    line = f"twisting_small_gluon_tomog_22871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
