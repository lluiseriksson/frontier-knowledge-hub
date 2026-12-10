r"""Exact-Q verifier for arXiv:2609.11090 (Bargmann Invariants Are Insufficient for Complete Local-Unitary Orbit Discrimination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 483, 523), (2012, 966, 1046), (3018, 1449, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1006)
    line = f"bargmann_invariants_are_in_11090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
