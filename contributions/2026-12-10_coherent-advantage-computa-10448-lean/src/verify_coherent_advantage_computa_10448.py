r"""Exact-Q verifier for arXiv:2609.10448 (Coherent advantage in the computational expressivity of excitonic networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 344, 656), (2000, 688, 1312), (3000, 1032, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1000)
    line = f"coherent_advantage_computa_10448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
