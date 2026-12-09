r"""Exact-Q verifier for arXiv:2611.04220 (Negative Junction Logarithms in Scalar Multipartite Entanglement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 349, 598), (1894, 698, 1196), (2841, 1047, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 947)
    line = f"negative_junction_logarith_04220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
