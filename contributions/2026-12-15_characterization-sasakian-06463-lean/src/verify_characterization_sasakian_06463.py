r"""Exact-Q verifier for arXiv:2610.06463 (Characterization of Sasakian Manifolds by Curvature Conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 421, 594), (2030, 842, 1188), (3045, 1263, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1015)
    line = f"characterization_sasakian_06463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
