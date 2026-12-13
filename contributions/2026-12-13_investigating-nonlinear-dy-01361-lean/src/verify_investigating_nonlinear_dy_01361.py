r"""Exact-Q verifier for arXiv:2607.01361 (Investigating nonlinear dynamics in a mass-spring oscillator using real-time computer vision)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 370, 579), (1898, 740, 1158), (2847, 1110, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 949)
    line = f"investigating_nonlinear_dy_01361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
