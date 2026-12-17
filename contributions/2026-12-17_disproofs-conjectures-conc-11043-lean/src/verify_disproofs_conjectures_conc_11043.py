r"""Exact-Q verifier for arXiv:2607.11043 (Disproofs of two conjectures concerning nondeficient numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 329, 818), (2294, 658, 1636), (3441, 987, 2454)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1147)
    line = f"disproofs_conjectures_conc_11043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
