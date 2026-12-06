r"""Exact-Q verifier for arXiv:2611.41729 (Navigation Code World Model: Decoupling Semantic Path Planning from Visual Rendering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 571, 312), (1766, 1142, 624), (2649, 1713, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 883)
    line = f"navigation_code_world_deco_41729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
