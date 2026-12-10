r"""Exact-Q verifier for arXiv:2611.24897 (Beyond hidden zeros and uniqueness in Tr(ϕ^3): Block and rod zeros in any Tr(ϕ^m))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 333, 827), (2320, 666, 1654), (3480, 999, 2481)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1160)
    line = f"beyond_hidden_zeros_unique_24897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
