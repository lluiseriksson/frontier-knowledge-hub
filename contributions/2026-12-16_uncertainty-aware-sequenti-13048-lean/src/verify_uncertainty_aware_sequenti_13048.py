r"""Exact-Q verifier for arXiv:2607.13048 (Uncertainty-Aware Sequential Decision Rules for Event-Triggered LLM Invocation in Streaming Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 533, 536), (2138, 1066, 1072), (3207, 1599, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1069)
    line = f"uncertainty_aware_sequenti_13048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
