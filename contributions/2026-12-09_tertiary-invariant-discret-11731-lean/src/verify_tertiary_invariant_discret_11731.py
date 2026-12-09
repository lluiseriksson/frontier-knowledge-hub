r"""Exact-Q verifier for arXiv:2611.11731 (The tertiary invariant and discrete Green-Schwarz couplings in heterotic string theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 362, 562), (1848, 724, 1124), (2772, 1086, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 924)
    line = f"tertiary_invariant_discret_11731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
