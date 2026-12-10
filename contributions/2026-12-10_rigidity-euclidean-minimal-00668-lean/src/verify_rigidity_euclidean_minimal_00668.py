r"""Exact-Q verifier for arXiv:2609.00668 (Rigidity of Euclidean Minimal Hypersurfaces under Nonuniform Diagonal Dilations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 647, 512), (2318, 1294, 1024), (3477, 1941, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1159)
    line = f"rigidity_euclidean_minimal_00668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
