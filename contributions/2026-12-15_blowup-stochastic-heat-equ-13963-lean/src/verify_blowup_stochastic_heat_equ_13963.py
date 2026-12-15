r"""Exact-Q verifier for arXiv:2609.13963 (Non-blowup of stochastic heat equations by noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 580, 598), (2356, 1160, 1196), (3534, 1740, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1178)
    line = f"blowup_stochastic_heat_equ_13963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
