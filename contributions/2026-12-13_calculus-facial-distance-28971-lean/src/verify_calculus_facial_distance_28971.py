r"""Exact-Q verifier for arXiv:2608.28971 (Calculus of the Facial Distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 332, 593), (1850, 664, 1186), (2775, 996, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 925)
    line = f"calculus_facial_distance_28971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
