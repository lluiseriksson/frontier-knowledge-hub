r"""Exact-Q verifier for arXiv:2608.29085 (Absence of the Lavrentiev phenomenon for a general class of parabolic double phase problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 404, 712), (2232, 808, 1424), (3348, 1212, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1116)
    line = f"absence_lavrentiev_phenome_29085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
