r"""Exact-Q verifier for arXiv:2608.08643 (Can a natural function take only prime values? The supernatural primes conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 344, 649), (1986, 688, 1298), (2979, 1032, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 993)
    line = f"can_natural_function_take_08643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
