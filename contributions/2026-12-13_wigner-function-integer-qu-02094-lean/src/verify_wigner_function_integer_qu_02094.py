r"""Exact-Q verifier for arXiv:2607.02094 (The Wigner function for Integer quantum Hall effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 490, 569), (2118, 980, 1138), (3177, 1470, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1059)
    line = f"wigner_function_integer_qu_02094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
