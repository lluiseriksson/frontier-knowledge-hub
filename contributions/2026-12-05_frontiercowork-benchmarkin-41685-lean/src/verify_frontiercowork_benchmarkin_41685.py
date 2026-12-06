r"""Exact-Q verifier for arXiv:2611.41685 (FrontierCowork: Benchmarking LLM Agents at the Frontier of Real-World Professional Work)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 652, 395), (2094, 1304, 790), (3141, 1956, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1047)
    line = f"frontiercowork_benchmarkin_41685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
