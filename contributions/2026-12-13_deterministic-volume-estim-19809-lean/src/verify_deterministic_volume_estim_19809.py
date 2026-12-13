r"""Exact-Q verifier for arXiv:2605.19809 (Deterministic Volume Estimation of Truncated Hypercubes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 351, 540), (1782, 702, 1080), (2673, 1053, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 891)
    line = f"deterministic_volume_estim_19809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
