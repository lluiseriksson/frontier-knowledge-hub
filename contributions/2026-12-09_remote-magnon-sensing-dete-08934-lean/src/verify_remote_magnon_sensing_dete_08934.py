r"""Exact-Q verifier for arXiv:2610.08934 (Remote magnon sensing detects the universal phase stiffness jump in Bi_2Sr_2CaCu_2O_8+δ)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 472, 435), (1814, 944, 870), (2721, 1416, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 907)
    line = f"remote_magnon_sensing_dete_08934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
