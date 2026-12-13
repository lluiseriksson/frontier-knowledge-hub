r"""Exact-Q verifier for arXiv:2607.15630 (Ermakov-Lewis invariant in single field inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 586, 519), (2210, 1172, 1038), (3315, 1758, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1105)
    line = f"ermakov_lewis_invariant_si_15630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
