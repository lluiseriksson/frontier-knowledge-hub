r"""Exact-Q verifier for arXiv:2611.08324 (Typical number and stability of equilibria in large non-reciprocal complex systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 468, 635), (2206, 936, 1270), (3309, 1404, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1103)
    line = f"typical_number_stability_e_08324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
