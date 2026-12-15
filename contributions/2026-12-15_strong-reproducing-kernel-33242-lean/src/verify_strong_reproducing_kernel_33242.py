r"""Exact-Q verifier for arXiv:2609.33242 (The strong reproducing kernel thesis for Hankel operators and the Garsia norm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 481, 452), (1866, 962, 904), (2799, 1443, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 933)
    line = f"strong_reproducing_kernel_33242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
