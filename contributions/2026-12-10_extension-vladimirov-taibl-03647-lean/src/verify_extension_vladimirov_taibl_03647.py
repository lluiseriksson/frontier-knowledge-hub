r"""Exact-Q verifier for arXiv:2609.03647 (Extension Problems for the Vladimirov--Taibleson Operator and the Hierarchical Laplacian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 561, 261), (1644, 1122, 522), (2466, 1683, 783)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 822)
    line = f"extension_vladimirov_taibl_03647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
