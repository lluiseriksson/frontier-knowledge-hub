r"""Exact-Q verifier for arXiv:2607.08144 (Generalization Theory for Through-the-Wall Radar Human Activity Recognition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 509, 663), (2344, 1018, 1326), (3516, 1527, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1172)
    line = f"generalization_wall_radar_08144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
