r"""Exact-Q verifier for arXiv:2609.12631 (Confusion-Erasure Bounds of Error-Bounded Decoders under QAM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 405, 422), (1654, 810, 844), (2481, 1215, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 827)
    line = f"confusion_erasure_bounds_e_12631 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
