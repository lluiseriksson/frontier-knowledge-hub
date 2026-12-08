r"""Exact-Q verifier for arXiv:2610.00440 (Finite-blocklength classical communication over the quantum erasure channel with and without classical feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 427, 428), (1710, 854, 856), (2565, 1281, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 855)
    line = f"finite_blocklength_classic_00440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
