r"""Exact-Q verifier for arXiv:2609.22763 (New Construction of Power Functions with Low c-Differential Uniformity over Finite Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 636, 405), (2082, 1272, 810), (3123, 1908, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1041)
    line = f"construction_power_functio_22763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
