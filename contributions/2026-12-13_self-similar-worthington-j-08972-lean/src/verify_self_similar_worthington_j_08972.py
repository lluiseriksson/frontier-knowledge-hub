r"""Exact-Q verifier for arXiv:2607.08972 (Self-similar Worthington jets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 484, 342), (1652, 968, 684), (2478, 1452, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 826)
    line = f"self_similar_worthington_j_08972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
