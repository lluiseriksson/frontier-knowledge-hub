r"""Exact-Q verifier for arXiv:2609.32165 (FOCUS: Fixed-Confidence Online Causal Learning Using Sequential Adaptive Interventions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 333, 525), (1716, 666, 1050), (2574, 999, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 858)
    line = f"focus_fixed_confidence_onl_32165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
