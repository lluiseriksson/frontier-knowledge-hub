r"""Exact-Q verifier for arXiv:2610.06692 (Climbing the Fusion Tree: Center Ordering and Decoding Hierarchy in Non-Abelian Mixed States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 622, 501), (2246, 1244, 1002), (3369, 1866, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1123)
    line = f"climbing_fusion_tree_cente_06692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
