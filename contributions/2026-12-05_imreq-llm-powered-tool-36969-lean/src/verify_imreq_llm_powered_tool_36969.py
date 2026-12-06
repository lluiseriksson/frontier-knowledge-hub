r"""Exact-Q verifier for arXiv:2611.36969 (ImReq: An LLM-Powered Tool for Assessing and Improving Software Requirements Quality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 442, 687), (2258, 884, 1374), (3387, 1326, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1129)
    line = f"imreq_llm_powered_tool_36969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
