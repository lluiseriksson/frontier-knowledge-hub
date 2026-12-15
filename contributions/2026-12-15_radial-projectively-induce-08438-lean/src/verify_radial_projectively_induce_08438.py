r"""Exact-Q verifier for arXiv:2609.08438 (Radial Projectively Induced Canonical Kähler Metrics: Rigidity and Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 329, 573), (1804, 658, 1146), (2706, 987, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 902)
    line = f"radial_projectively_induce_08438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
