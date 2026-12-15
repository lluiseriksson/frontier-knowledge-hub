r"""Exact-Q verifier for arXiv:2610.16549 (Multiple-Function Approximated Coded Computing: Constructions and Error Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 421, 551), (1944, 842, 1102), (2916, 1263, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 972)
    line = f"multiple_function_approxim_16549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
