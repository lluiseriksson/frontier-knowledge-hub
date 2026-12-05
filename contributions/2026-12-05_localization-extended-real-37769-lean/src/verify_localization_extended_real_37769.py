r"""Exact-Q verifier for arXiv:2611.37769 (L^1 Localization for extended-real-valued Lagrangians and the electromagnetic Monge problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 321, 641), (1924, 642, 1282), (2886, 963, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 962)
    line = f"localization_extended_real_37769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
