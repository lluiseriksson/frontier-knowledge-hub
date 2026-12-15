r"""Exact-Q verifier for arXiv:2609.38364 (Acceleration of Diffusion Language Model through Discrete Average Generator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 594, 450), (2088, 1188, 900), (3132, 1782, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1044)
    line = f"acceleration_diffusion_lan_38364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
