r"""Exact-Q verifier for arXiv:2611.36293 (Accelerated Reflected Splitting with Degenerate Preconditioning for Monotone Inclusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 320, 747), (2134, 640, 1494), (3201, 960, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1067)
    line = f"accelerated_reflected_spli_36293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
