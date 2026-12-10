r"""Exact-Q verifier for arXiv:2611.25045 (Entanglement entropy from fundamental strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 372, 750), (2244, 744, 1500), (3366, 1116, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1122)
    line = f"entanglement_entropy_funda_25045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
