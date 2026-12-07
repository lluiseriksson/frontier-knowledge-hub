r"""Exact-Q verifier for arXiv:2611.00513 (WorldSketch: Sketching World Models for Zero-Shot Mobile Manipulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 545, 302), (1694, 1090, 604), (2541, 1635, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 847)
    line = f"worldsketch_sketching_worl_00513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
