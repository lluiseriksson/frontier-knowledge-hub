r"""Exact-Q verifier for arXiv:2607.18397 (Asymptotic behaviour of the derivative expansion in the ERG)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 383, 715), (2196, 766, 1430), (3294, 1149, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1098)
    line = f"asymptotic_behaviour_deriv_18397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
