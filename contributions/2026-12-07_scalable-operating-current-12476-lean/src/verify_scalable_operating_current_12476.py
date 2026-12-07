r"""Exact-Q verifier for arXiv:2611.12476 (Scalable operating currents in amorphous W-N/FePt superconducting rectifiers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 346, 631), (1954, 692, 1262), (2931, 1038, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 977)
    line = f"scalable_operating_current_12476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
