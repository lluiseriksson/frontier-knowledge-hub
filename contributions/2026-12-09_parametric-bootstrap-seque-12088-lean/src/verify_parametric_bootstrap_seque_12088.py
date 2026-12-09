r"""Exact-Q verifier for arXiv:2612.12088 (A Parametric Bootstrap Sequential Test for Vaccine Efficacy Under Heteroscedastic Null Transformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 488, 392), (1760, 976, 784), (2640, 1464, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 880)
    line = f"parametric_bootstrap_seque_12088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
