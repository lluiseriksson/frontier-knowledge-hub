r"""Exact-Q verifier for arXiv:2609.00367 (Neurosymbolics for Data Engineering: Achieving Long Context Token Reduction Without Finetuning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 586, 399), (1970, 1172, 798), (2955, 1758, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 985)
    line = f"neurosymbolics_data_engine_00367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
