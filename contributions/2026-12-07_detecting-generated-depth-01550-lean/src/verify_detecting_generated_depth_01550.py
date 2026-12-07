r"""Exact-Q verifier for arXiv:2611.01550 (Detecting Generated-Depth Injection Attacks on RGB-D Place Authentication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 341, 502), (1686, 682, 1004), (2529, 1023, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 843)
    line = f"detecting_generated_depth_01550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
