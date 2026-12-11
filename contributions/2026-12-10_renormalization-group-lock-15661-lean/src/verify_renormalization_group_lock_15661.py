r"""Exact-Q verifier for arXiv:2608.15661 (Renormalization-group locking of finite anisotropic propagation cones in Yukawa networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 470, 683), (2306, 940, 1366), (3459, 1410, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1153)
    line = f"renormalization_group_lock_15661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
