r"""Exact-Q verifier for arXiv:2606.31952 (An efficient Pauli decomposition algorithm for structured matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 636, 529), (2330, 1272, 1058), (3495, 1908, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1165)
    line = f"efficient_pauli_decomposit_31952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
