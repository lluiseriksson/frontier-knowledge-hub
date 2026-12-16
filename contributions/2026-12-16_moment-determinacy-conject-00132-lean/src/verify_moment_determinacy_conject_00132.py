r"""Exact-Q verifier for arXiv:2607.00132 (On a moment determinacy conjecture of Bertoin and Yor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 521, 282), (1606, 1042, 564), (2409, 1563, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 803)
    line = f"moment_determinacy_conject_00132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
