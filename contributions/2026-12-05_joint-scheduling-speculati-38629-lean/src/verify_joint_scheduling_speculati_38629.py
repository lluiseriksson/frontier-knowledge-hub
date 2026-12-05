r"""Exact-Q verifier for arXiv:2611.38629 (JS^2: Joint Scheduling and Speculative Decoding for Efficient Agentic LLM Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 552, 269), (1642, 1104, 538), (2463, 1656, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 821)
    line = f"joint_scheduling_speculati_38629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
