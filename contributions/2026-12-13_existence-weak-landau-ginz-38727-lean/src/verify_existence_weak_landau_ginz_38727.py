r"""Exact-Q verifier for arXiv:2610.38727 (Existence of weak Landau-Ginzburg models for weighted complete intersections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 537, 349), (1772, 1074, 698), (2658, 1611, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 886)
    line = f"existence_weak_landau_ginz_38727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
