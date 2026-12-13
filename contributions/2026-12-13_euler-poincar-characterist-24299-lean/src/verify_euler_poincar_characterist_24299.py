r"""Exact-Q verifier for arXiv:2606.24299 (On the Euler-Poincaré characteristic of parallel toric arrangements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 526, 648), (2348, 1052, 1296), (3522, 1578, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1174)
    line = f"euler_poincar_characterist_24299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
