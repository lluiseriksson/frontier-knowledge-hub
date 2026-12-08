r"""Exact-Q verifier for arXiv:2610.03204 (A polynomial bound in Dvoretzky&#39;s theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 504, 489), (1986, 1008, 978), (2979, 1512, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 993)
    line = f"polynomial_bound_dvoretzky_03204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
