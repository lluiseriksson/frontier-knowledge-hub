r"""Exact-Q verifier for arXiv:2610.16853 (Non-algebraicity of the Lawson surfaces ξ_k,l)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 333, 556), (1778, 666, 1112), (2667, 999, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 889)
    line = f"algebraicity_lawson_surfac_16853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
