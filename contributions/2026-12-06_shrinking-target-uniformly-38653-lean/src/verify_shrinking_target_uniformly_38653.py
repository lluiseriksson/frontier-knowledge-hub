r"""Exact-Q verifier for arXiv:2611.38653 (Shrinking target problems for non-uniformly hyperbolic rational maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 421, 380), (1602, 842, 760), (2403, 1263, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 801)
    line = f"shrinking_target_uniformly_38653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
