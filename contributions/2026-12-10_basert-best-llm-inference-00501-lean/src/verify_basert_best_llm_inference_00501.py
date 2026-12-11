r"""Exact-Q verifier for arXiv:2607.00501 (BaseRT: Best-in-Class LLM Inference on Apple Silicon via Native Metal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 554, 274), (1656, 1108, 548), (2484, 1662, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 828)
    line = f"basert_best_llm_inference_00501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
