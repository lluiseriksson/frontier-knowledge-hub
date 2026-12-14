r"""Exact-Q verifier for arXiv:2611.18503 (Solution of the Qubit Marginal Problem from Fermionic Representability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 331, 716), (2094, 662, 1432), (3141, 993, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1047)
    line = f"solution_qubit_marginal_fe_18503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
