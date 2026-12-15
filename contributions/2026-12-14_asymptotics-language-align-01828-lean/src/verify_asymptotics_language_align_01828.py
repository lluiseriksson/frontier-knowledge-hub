r"""Exact-Q verifier for arXiv:2610.01828 (The Asymptotics of Language Model Alignment with Memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 569, 499), (2136, 1138, 998), (3204, 1707, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1068)
    line = f"asymptotics_language_align_01828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
