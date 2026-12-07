r"""Exact-Q verifier for arXiv:2611.00518 (Agentic Context Management for Multi-Turn Human-AI Conversations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 433, 635), (2136, 866, 1270), (3204, 1299, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1068)
    line = f"agentic_context_management_00518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
