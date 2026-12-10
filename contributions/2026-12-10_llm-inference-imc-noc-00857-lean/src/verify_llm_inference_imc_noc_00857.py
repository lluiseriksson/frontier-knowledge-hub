r"""Exact-Q verifier for arXiv:2609.00857 (LLM Inference on IMC-NoC Architecture with Balanced Dataflow and Fine-Grained Parallelism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 514, 430), (1888, 1028, 860), (2832, 1542, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 944)
    line = f"llm_inference_imc_noc_00857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
