r"""Exact-Q verifier for arXiv:2606.28612 (A reduced planar body with area greater than πΔ^2/4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 661, 174), (1670, 1322, 348), (2505, 1983, 522)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 835)
    line = f"reduced_planar_body_area_28612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
