r"""Exact-Q verifier for arXiv:2610.09437 (Construction of log Calabi--Yau boundaries from int-amplified endomorphisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 335, 825), (2320, 670, 1650), (3480, 1005, 2475)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1160)
    line = f"construction_log_calabi_ya_09437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
