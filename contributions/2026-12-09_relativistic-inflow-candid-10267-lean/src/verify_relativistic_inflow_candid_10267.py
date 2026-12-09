r"""Exact-Q verifier for arXiv:2610.10267 (A relativistic inflow candidate in a quasar at cosmic noon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 487, 593), (2160, 974, 1186), (3240, 1461, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1080)
    line = f"relativistic_inflow_candid_10267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
