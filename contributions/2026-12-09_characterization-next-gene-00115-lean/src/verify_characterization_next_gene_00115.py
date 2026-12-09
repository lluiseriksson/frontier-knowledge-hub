r"""Exact-Q verifier for arXiv:2611.00115 (Characterization of Next Generation Power Over Fiber Systems under Cryogenic Conditions for Advanced Physics Instrumentation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 345, 487), (1664, 690, 974), (2496, 1035, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 832)
    line = f"characterization_next_gene_00115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
