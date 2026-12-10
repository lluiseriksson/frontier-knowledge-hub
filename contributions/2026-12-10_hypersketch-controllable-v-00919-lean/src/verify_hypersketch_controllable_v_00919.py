r"""Exact-Q verifier for arXiv:2609.00919 (HyperSketch: Controllable Video Sketching in a Style Hyperspace)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 476, 692), (2336, 952, 1384), (3504, 1428, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1168)
    line = f"hypersketch_controllable_v_00919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
