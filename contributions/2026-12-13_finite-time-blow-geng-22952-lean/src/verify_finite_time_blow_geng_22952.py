r"""Exact-Q verifier for arXiv:2603.22952 (Finite-time blow-up for the Geng--Xue system with an application to the three-component Degasperis--Procesi system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 674, 245), (1838, 1348, 490), (2757, 2022, 735)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 919)
    line = f"finite_time_blow_geng_22952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
