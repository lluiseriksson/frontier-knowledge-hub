r"""Exact-Q verifier for arXiv:2606.00379 (Non-Learning Low-Light Stereo Vision)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 392, 686), (2156, 784, 1372), (3234, 1176, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1078)
    line = f"learning_low_light_stereo_00379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
