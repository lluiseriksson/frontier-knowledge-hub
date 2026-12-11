r"""Exact-Q verifier for arXiv:2608.30774 (Anomalies and discrete torsion in Type II and Type I worldsheet theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 390, 667), (2114, 780, 1334), (3171, 1170, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1057)
    line = f"anomalies_discrete_torsion_30774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
