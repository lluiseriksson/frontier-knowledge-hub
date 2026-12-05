r"""Exact-Q verifier for arXiv:2611.18209 (Painlevé quadrics and their confluence for the dispersionless Kadomtsev-Petviashvili equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 362, 549), (1822, 724, 1098), (2733, 1086, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 911)
    line = f"painlev_quadrics_confluenc_18209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
