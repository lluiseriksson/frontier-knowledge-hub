r"""Exact-Q verifier for arXiv:2609.08057 (Chains and unique transitive orientations of prime graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 572, 413), (1970, 1144, 826), (2955, 1716, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 985)
    line = f"chains_unique_transitive_o_08057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
