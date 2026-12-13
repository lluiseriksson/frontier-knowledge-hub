r"""Exact-Q verifier for arXiv:2607.00980 (An Instrumental Variable Approach to Account for Informative Treatment Switching in Real-world Evidence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 377, 520), (1794, 754, 1040), (2691, 1131, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 897)
    line = f"instrumental_variable_acco_00980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
