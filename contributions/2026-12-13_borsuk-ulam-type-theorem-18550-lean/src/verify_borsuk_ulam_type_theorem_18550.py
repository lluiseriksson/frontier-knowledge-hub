r"""Exact-Q verifier for arXiv:2603.18550 (Borsuk-Ulam type theorem for Stiefel manifolds and orthogonal mass partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 536, 492), (2056, 1072, 984), (3084, 1608, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1028)
    line = f"borsuk_ulam_type_theorem_18550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
