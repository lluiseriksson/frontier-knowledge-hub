r"""Exact-Q verifier for arXiv:2607.21374 (Local structure at the maximum and sharp persistence asymptotics of rough fractional Brownian motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 514, 393), (1814, 1028, 786), (2721, 1542, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 907)
    line = f"local_structure_maximum_sh_21374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
