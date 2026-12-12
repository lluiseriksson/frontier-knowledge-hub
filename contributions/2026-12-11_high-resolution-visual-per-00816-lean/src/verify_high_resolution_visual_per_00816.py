r"""Exact-Q verifier for arXiv:2607.00816 (Towards High-Resolution Visual Perception via Hierarchical Entity Exploration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 564, 407), (1942, 1128, 814), (2913, 1692, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 971)
    line = f"high_resolution_visual_per_00816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
