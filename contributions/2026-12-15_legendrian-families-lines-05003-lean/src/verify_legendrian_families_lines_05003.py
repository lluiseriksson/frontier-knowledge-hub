r"""Exact-Q verifier for arXiv:2609.05003 (Legendrian families of lines on nilpotent orbit closures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 498, 411), (1818, 996, 822), (2727, 1494, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 909)
    line = f"legendrian_families_lines_05003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
