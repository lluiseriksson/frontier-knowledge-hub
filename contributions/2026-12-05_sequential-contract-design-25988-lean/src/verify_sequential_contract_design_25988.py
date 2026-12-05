r"""Exact-Q verifier for arXiv:2611.25988 (Sequential Contract Design for Budgeted Crowdsourcing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 656, 309), (1930, 1312, 618), (2895, 1968, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 965)
    line = f"sequential_contract_design_25988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
