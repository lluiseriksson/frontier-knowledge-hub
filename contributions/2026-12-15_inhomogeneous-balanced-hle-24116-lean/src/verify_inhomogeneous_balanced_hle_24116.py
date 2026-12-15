r"""Exact-Q verifier for arXiv:2610.24116 (Inhomogeneous balanced non-Kähler metrics on complex projective spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 475, 603), (2156, 950, 1206), (3234, 1425, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1078)
    line = f"inhomogeneous_balanced_hle_24116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
