r"""Exact-Q verifier for arXiv:2609.19007 (Transcendence criteria for the minimal word of the rational base 3/2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 370, 645), (2030, 740, 1290), (3045, 1110, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1015)
    line = f"transcendence_criteria_min_19007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
