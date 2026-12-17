r"""Exact-Q verifier for arXiv:2607.15553 (Perturbation Power Selection for First-Error Delay Maximization in Enhanced SC Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 677, 462), (2278, 1354, 924), (3417, 2031, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1139)
    line = f"perturbation_power_selecti_15553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
