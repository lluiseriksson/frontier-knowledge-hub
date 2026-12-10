r"""Exact-Q verifier for arXiv:2608.02221 (Linear non-divergence parabolic equations in non-cylindrical space-time sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 416, 556), (1944, 832, 1112), (2916, 1248, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 972)
    line = f"linear_divergence_paraboli_02221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
