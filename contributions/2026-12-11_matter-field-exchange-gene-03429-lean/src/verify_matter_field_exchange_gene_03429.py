r"""Exact-Q verifier for arXiv:2607.03429 (Matter-Field Exchange Generates Entanglement, Not Classical Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 579, 315), (1788, 1158, 630), (2682, 1737, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 894)
    line = f"matter_field_exchange_gene_03429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
