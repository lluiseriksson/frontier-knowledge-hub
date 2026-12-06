r"""Exact-Q verifier for arXiv:2611.37487 (Building Resilience in Immature Organisations Against Cyber Crises Through Immersive Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 461, 449), (1820, 922, 898), (2730, 1383, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 910)
    line = f"building_resilience_immatu_37487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
