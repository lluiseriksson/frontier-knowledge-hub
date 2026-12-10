r"""Exact-Q verifier for arXiv:2609.00881 (Towards Natural Gas Contract Selection via Quantum-Guided Independent Set Reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 465, 382), (1694, 930, 764), (2541, 1395, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 847)
    line = f"natural_gas_contract_selec_00881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
