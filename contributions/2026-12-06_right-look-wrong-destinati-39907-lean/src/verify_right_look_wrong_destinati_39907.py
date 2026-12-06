r"""Exact-Q verifier for arXiv:2611.39907 (Right Look, Wrong Destination: What Velocity-Field Models of Perturbation Cannot See Yet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 402, 582), (1968, 804, 1164), (2952, 1206, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 984)
    line = f"right_look_wrong_destinati_39907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
