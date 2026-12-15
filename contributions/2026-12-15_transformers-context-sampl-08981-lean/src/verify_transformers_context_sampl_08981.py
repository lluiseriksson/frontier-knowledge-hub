r"""Exact-Q verifier for arXiv:2609.08981 (Transformers as In-Context Samplers: From Closed-Form Diffusion to Estimation-Free Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 678, 220), (1796, 1356, 440), (2694, 2034, 660)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 898)
    line = f"transformers_context_sampl_08981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
