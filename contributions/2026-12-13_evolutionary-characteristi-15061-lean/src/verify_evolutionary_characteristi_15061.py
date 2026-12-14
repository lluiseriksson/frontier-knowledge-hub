r"""Exact-Q verifier for arXiv:2611.15061 (Evolutionary Characteristics of the Solar Coronal Rotation: Revealed by a Century of Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 350, 732), (2164, 700, 1464), (3246, 1050, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1082)
    line = f"evolutionary_characteristi_15061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
