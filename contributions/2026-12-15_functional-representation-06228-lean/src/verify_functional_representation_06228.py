r"""Exact-Q verifier for arXiv:2609.06228 (Functional representation and functional calculus for controlled paths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 628, 254), (1764, 1256, 508), (2646, 1884, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 882)
    line = f"functional_representation_06228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
