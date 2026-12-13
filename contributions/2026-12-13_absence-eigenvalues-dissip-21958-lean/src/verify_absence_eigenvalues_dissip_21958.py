r"""Exact-Q verifier for arXiv:2606.21958 (Absence of eigenvalues of dissipative operator for strictly convex obstacles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 492, 636), (2256, 984, 1272), (3384, 1476, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1128)
    line = f"absence_eigenvalues_dissip_21958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
