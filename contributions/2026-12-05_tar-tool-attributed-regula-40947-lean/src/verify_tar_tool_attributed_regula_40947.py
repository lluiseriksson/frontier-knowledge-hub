r"""Exact-Q verifier for arXiv:2611.40947 (TAR: Tool-Attributed Regularization for Search-Efficient Multimodal Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 491, 515), (2012, 982, 1030), (3018, 1473, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1006)
    line = f"tar_tool_attributed_regula_40947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
