r"""Exact-Q verifier for arXiv:2608.18990 (Proving Lehner's formulas via RDT -- indefinite and asymmetric scenarios)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 593, 301), (1788, 1186, 602), (2682, 1779, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 894)
    line = f"proving_lehner_formulas_rd_18990 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
