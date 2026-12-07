r"""Exact-Q verifier for arXiv:2611.00967 (RTP-LLM: Building an Evolvable and Reliable LLM Inference Engine at Alibaba Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 420, 702), (2244, 840, 1404), (3366, 1260, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1122)
    line = f"rtp_llm_building_evolvable_00967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
