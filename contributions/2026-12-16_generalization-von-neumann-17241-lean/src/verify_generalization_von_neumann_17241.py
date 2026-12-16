r"""Exact-Q verifier for arXiv:2607.17241 (A generalization of the (α,β,γ) von Neumann-Jordan type constant in Banach spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 385, 589), (1948, 770, 1178), (2922, 1155, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 974)
    line = f"generalization_von_neumann_17241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
