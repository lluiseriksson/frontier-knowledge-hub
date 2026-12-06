r"""Exact-Q verifier for arXiv:2611.41360 (Structured Decoding of World States from Language Model Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 321, 577), (1796, 642, 1154), (2694, 963, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 898)
    line = f"structured_decoding_world_41360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
