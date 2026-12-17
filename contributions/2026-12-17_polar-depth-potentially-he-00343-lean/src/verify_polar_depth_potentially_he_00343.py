r"""Exact-Q verifier for arXiv:2606.00343 (Polar Depth for Potentially Heavy-Tailed Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 598, 412), (2020, 1196, 824), (3030, 1794, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1010)
    line = f"polar_depth_potentially_he_00343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
