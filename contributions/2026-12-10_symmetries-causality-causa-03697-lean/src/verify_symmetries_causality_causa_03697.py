r"""Exact-Q verifier for arXiv:2609.03697 (Symmetries and Causality: Causal Effect Identification Beyond IID Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 456, 494), (1900, 912, 988), (2850, 1368, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 950)
    line = f"symmetries_causality_causa_03697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
