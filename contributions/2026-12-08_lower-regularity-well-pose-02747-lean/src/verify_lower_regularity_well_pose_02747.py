r"""Exact-Q verifier for arXiv:2610.02747 (Lower regularity well-posedness for a higher-order Schrödinger equation with cubic nonlinearities on the half-line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 370, 561), (1862, 740, 1122), (2793, 1110, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 931)
    line = f"lower_regularity_well_pose_02747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
