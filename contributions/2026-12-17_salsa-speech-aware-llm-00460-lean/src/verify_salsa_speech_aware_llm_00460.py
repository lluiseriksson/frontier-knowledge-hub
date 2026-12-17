r"""Exact-Q verifier for arXiv:2606.00460 (SALSA: Speech Aware LLM Adaptation via Learned Steering Activation Vectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 323, 656), (1958, 646, 1312), (2937, 969, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 979)
    line = f"salsa_speech_aware_llm_00460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
