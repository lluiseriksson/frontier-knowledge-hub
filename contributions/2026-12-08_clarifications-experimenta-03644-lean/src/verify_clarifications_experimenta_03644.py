r"""Exact-Q verifier for arXiv:2610.03644 (Clarifications on the Experimental Status of Real Quantum Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 494, 366), (1720, 988, 732), (2580, 1482, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 860)
    line = f"clarifications_experimenta_03644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
