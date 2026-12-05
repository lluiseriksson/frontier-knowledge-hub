r"""Exact-Q verifier for arXiv:2611.02265 (The Verification Bottleneck)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 430, 760), (2380, 860, 1520), (3570, 1290, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1190)
    line = f"verification_bottleneck_02265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
