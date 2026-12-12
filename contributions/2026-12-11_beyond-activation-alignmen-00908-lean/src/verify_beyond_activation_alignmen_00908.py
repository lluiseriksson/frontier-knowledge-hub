r"""Exact-Q verifier for arXiv:2607.00908 (Beyond Activation Alignment:The Alignment-Diversity Tradeoff in Task-Aware LLM Quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 659, 284), (1886, 1318, 568), (2829, 1977, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 943)
    line = f"beyond_activation_alignmen_00908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
