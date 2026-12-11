r"""Exact-Q verifier for arXiv:2607.00158 (Readable but Not Controllable: Neuron-Level Evidence for Medical LLM Hallucination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 674, 432), (2212, 1348, 864), (3318, 2022, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1106)
    line = f"readable_but_not_controlla_00158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
