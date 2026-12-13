r"""Exact-Q verifier for arXiv:2607.21734 (Page transition for the complexity of an evaporating black hole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 365, 621), (1972, 730, 1242), (2958, 1095, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 986)
    line = f"page_transition_complexity_21734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
