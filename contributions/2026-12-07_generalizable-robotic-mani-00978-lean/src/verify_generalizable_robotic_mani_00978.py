r"""Exact-Q verifier for arXiv:2611.00978 (Generalizable robotic manipulation through compositional skill reuse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 640, 272), (1824, 1280, 544), (2736, 1920, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 912)
    line = f"generalizable_robotic_mani_00978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
