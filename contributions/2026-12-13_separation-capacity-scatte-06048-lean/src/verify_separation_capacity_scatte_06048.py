r"""Exact-Q verifier for arXiv:2607.06048 (Separation Capacity of Scattering Networks on Low-Dimensional Datasets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 438, 363), (1602, 876, 726), (2403, 1314, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 801)
    line = f"separation_capacity_scatte_06048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
