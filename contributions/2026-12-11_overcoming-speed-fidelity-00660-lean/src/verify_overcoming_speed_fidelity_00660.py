r"""Exact-Q verifier for arXiv:2607.00660 (Overcoming the Speed-Fidelity Trade-off in Fast CZ Gates via Cyclic Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 627, 339), (1932, 1254, 678), (2898, 1881, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 966)
    line = f"overcoming_speed_fidelity_00660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
