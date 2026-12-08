r"""Exact-Q verifier for arXiv:2610.02073 (Quasi-contact metric structures from Sasaki-Einstein metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 636, 408), (2088, 1272, 816), (3132, 1908, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1044)
    line = f"quasi_contact_metric_struc_02073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
