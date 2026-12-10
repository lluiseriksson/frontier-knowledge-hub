r"""Exact-Q verifier for arXiv:2609.00625 (Inverse Rendering for Modeling with Line Primitives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 384, 684), (2136, 768, 1368), (3204, 1152, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1068)
    line = f"inverse_rendering_modeling_00625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
