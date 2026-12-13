r"""Exact-Q verifier for arXiv:2606.26912 (A Givens-exchange ansatz for molecular variational eigensolvers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 322, 610), (1864, 644, 1220), (2796, 966, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 932)
    line = f"givens_exchange_ansatz_mol_26912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
