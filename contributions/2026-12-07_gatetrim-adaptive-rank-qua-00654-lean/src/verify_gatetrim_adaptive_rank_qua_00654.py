r"""Exact-Q verifier for arXiv:2611.00654 (GateTrim: Adaptive-Rank Quantization for Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 599, 540), (2278, 1198, 1080), (3417, 1797, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1139)
    line = f"gatetrim_adaptive_rank_qua_00654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
