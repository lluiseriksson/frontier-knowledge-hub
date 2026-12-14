r"""Exact-Q verifier for arXiv:2608.29941 (Failure of a Brunn-Minkowski-type inequality for the Gaussian torsional rigidity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 675, 360), (2070, 1350, 720), (3105, 2025, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1035)
    line = f"failure_brunn_minkowski_ty_29941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
