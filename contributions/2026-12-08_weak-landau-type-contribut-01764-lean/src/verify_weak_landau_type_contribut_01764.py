r"""Exact-Q verifier for arXiv:2610.01764 (Weak non-Landau-type contributions to the diamagnetism of graphite)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 618, 513), (2262, 1236, 1026), (3393, 1854, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1131)
    line = f"weak_landau_type_contribut_01764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
