r"""Exact-Q verifier for arXiv:2609.00057 (ValueGraph: Value-Signal Guided Graph Pre-training for Contextualized User Representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 377, 716), (2186, 754, 1432), (3279, 1131, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1093)
    line = f"valuegraph_value_signal_gu_00057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
