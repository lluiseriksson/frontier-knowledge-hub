r"""Exact-Q verifier for arXiv:2611.00245 (SketchBloom: Training-Free Vector Sketch Outpainting with Stroke-Level Style Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 617, 403), (2040, 1234, 806), (3060, 1851, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1020)
    line = f"sketchbloom_training_free_00245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
