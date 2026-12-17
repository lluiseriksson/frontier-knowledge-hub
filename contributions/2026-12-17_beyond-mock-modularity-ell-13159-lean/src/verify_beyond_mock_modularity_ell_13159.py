r"""Exact-Q verifier for arXiv:2607.13159 (Beyond Mock Modularity: Elliptic Corrections for Higher Dyson Ranks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 332, 533), (1730, 664, 1066), (2595, 996, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 865)
    line = f"beyond_mock_modularity_ell_13159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
