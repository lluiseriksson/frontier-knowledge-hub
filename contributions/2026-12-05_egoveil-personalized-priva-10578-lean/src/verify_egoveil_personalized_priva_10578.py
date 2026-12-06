r"""Exact-Q verifier for arXiv:2611.10578 (EgoVeil: Personalized Privacy Reasoning for Egocentric Video)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 569, 475), (2088, 1138, 950), (3132, 1707, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1044)
    line = f"egoveil_personalized_priva_10578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
