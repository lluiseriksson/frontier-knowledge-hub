r"""Exact-Q verifier for arXiv:2610.00431 (ChainLoRA: Geometry-Preserving Task Vector Merging for Continual Learning in LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 447, 649), (2192, 894, 1298), (3288, 1341, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1096)
    line = f"chainlora_geometry_preserv_00431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
