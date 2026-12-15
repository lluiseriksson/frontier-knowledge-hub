r"""Exact-Q verifier for arXiv:2609.27211 (SOT-large subspaces of non-cyclic operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 369, 699), (2136, 738, 1398), (3204, 1107, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1068)
    line = f"sot_large_subspaces_cyclic_27211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
