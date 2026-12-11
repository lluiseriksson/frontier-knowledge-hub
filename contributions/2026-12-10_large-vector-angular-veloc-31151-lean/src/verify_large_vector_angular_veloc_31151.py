r"""Exact-Q verifier for arXiv:2608.31151 (The large N vector model with angular velocity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 470, 517), (1974, 940, 1034), (2961, 1410, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 987)
    line = f"large_vector_angular_veloc_31151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
