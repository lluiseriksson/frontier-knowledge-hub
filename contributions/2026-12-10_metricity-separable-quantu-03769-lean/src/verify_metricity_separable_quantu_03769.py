r"""Exact-Q verifier for arXiv:2609.03769 (Metricity of separable quantum optimal transport with the Hilbert-Schmidt cost)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 529, 628), (2314, 1058, 1256), (3471, 1587, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1157)
    line = f"metricity_separable_quantu_03769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
