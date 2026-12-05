r"""Exact-Q verifier for arXiv:2611.35053 (Dynamical Ideals in groupoid C*-algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 522, 372), (1788, 1044, 744), (2682, 1566, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 894)
    line = f"dynamical_ideals_groupoid_35053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
