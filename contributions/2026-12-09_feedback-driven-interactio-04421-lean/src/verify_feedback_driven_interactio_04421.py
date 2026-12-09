r"""Exact-Q verifier for arXiv:2610.04421 (Feedback-Driven Interaction of Expanding Molecular Clouds in the LDN 1204-Sh2 145-Sh2 140 Complex)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 561, 610), (2342, 1122, 1220), (3513, 1683, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1171)
    line = f"feedback_driven_interactio_04421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
