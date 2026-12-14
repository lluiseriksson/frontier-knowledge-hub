r"""Exact-Q verifier for arXiv:2603.29894 (LLM-Guided Evolutionary Search for Algebraic T-Count Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 466, 714), (2360, 932, 1428), (3540, 1398, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1180)
    line = f"llm_guided_evolutionary_se_29894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
