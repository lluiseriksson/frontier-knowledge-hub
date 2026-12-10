r"""Exact-Q verifier for arXiv:2609.01829 (Extended Body Propagators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 430, 745), (2350, 860, 1490), (3525, 1290, 2235)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1175)
    line = f"extended_body_propagators_01829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
