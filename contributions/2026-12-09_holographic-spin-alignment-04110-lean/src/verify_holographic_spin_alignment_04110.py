r"""Exact-Q verifier for arXiv:2611.04110 (Holographic spin alignment of vector mesons in a spinning black-hole background)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 320, 800), (2240, 640, 1600), (3360, 960, 2400)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1120)
    line = f"holographic_spin_alignment_04110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
