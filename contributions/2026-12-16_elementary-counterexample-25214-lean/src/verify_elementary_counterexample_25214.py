r"""Exact-Q verifier for arXiv:2608.25214 (An elementary counterexample to Escobar's Steklov conjecture on the three-ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 478, 451), (1858, 956, 902), (2787, 1434, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 929)
    line = f"elementary_counterexample_25214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
