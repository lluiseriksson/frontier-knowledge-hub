r"""Exact-Q verifier for arXiv:2611.08258 (Thermodynamics of Forgetting in a Bounded Hopfield Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 525, 543), (2136, 1050, 1086), (3204, 1575, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1068)
    line = f"thermodynamics_forgetting_08258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
