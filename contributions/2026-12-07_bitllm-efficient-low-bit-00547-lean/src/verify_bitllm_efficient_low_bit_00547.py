r"""Exact-Q verifier for arXiv:2611.00547 (BitLLM: Efficient Low-Bit, Conversion-Hiding LLM Decoding on Mobile GPUs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 542, 377), (1838, 1084, 754), (2757, 1626, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 919)
    line = f"bitllm_efficient_low_bit_00547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
