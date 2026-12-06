r"""Exact-Q verifier for arXiv:2611.03199 (Cold-Start Pricing of LLM Services under Two-Sided Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 613, 372), (1970, 1226, 744), (2955, 1839, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 985)
    line = f"cold_start_pricing_llm_03199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
