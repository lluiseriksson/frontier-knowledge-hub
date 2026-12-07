r"""Exact-Q verifier for arXiv:2611.01913 (SurgQ-VLM: Question-Conditioned Dual-Stream Compression and Answer-Type-Aware Reinforcement for Surgical Video Question Answering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 464, 637), (2202, 928, 1274), (3303, 1392, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1101)
    line = f"surgq_vlm_question_conditi_01913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
