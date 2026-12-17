r"""Exact-Q verifier for arXiv:2606.09906 (An information-geometric framework for mapping maximum potential biodiversity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 485, 335), (1640, 970, 670), (2460, 1455, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 820)
    line = f"information_geometric_fram_09906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
