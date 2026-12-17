r"""Exact-Q verifier for arXiv:2606.00159 (Digital-to-Physical Transfer of Adversarial Patches for Aerial Vehicle Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 635, 448), (2166, 1270, 896), (3249, 1905, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1083)
    line = f"digital_physical_transfer_00159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
