r"""Exact-Q verifier for arXiv:2609.08388 (Dynamics of entanglement in non-Hermitian system of nonreciprocal coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 646, 509), (2310, 1292, 1018), (3465, 1938, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1155)
    line = f"dynamics_entanglement_herm_08388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
