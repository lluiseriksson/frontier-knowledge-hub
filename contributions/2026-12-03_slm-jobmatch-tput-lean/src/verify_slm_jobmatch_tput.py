"""Exact-Q verifier for arXiv:2612.04106 (Industrial SLM vs long-CoT LLM job-matching throughput)."""
import hashlib
from fractions import Fraction

def main():
    budget = 64000
    l_slm, l_cot = 64, 512
    assert budget // l_cot < budget // l_slm
    assert Fraction(budget // l_slm, budget // l_cot) == Fraction(8, 1)
    line = f"slm_conc={budget // l_slm} cot_conc={budget // l_cot} gain=8x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
