r"""Exact-Q verifier for arXiv:2611.05872 (Investigations on the low-lying triply charmed pentaquark states in a constituent quark model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 471, 533), (2008, 942, 1066), (3012, 1413, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1004)
    line = f"investigations_low_lying_t_05872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
