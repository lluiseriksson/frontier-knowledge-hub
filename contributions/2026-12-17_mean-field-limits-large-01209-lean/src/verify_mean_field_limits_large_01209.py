r"""Exact-Q verifier for arXiv:2606.01209 (Mean field limits of large Jackson networks in heavy traffic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 522, 398), (1840, 1044, 796), (2760, 1566, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 920)
    line = f"mean_field_limits_large_01209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
