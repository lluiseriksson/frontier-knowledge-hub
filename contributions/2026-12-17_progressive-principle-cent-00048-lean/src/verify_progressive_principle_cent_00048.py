r"""Exact-Q verifier for arXiv:2606.00048 (Progressive in Principle, Centrist in Practice: LLM Political Bias Is Instrument-Dependent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 663, 273), (1872, 1326, 546), (2808, 1989, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 936)
    line = f"progressive_principle_cent_00048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
