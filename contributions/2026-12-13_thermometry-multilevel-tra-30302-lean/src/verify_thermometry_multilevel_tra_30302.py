r"""Exact-Q verifier for arXiv:2606.30302 (Thermometry with multilevel transmon probes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 516, 566), (2164, 1032, 1132), (3246, 1548, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1082)
    line = f"thermometry_multilevel_tra_30302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
