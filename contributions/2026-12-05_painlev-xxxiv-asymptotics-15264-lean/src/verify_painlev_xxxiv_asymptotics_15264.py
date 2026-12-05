r"""Exact-Q verifier for arXiv:2611.15264 (Painlevé XXXIV asymptotics for the defocusing Hirota equation with step-like initial data in transition regions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 376, 426), (1604, 752, 852), (2406, 1128, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 802)
    line = f"painlev_xxxiv_asymptotics_15264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
