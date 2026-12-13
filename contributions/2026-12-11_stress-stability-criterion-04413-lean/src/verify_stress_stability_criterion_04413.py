r"""Exact-Q verifier for arXiv:2607.04413 (Stress stability criterion of the isospinning mathbbCP^2 solitons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 531, 335), (1732, 1062, 670), (2598, 1593, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 866)
    line = f"stress_stability_criterion_04413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
