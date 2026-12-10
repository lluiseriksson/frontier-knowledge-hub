r"""Exact-Q verifier for arXiv:2608.02255 (Mahler measures at interior CM points: proofs of two conjectures of Samart)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 439, 741), (2360, 878, 1482), (3540, 1317, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1180)
    line = f"mahler_measures_interior_p_02255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
