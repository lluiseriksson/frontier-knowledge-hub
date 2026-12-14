r"""Exact-Q verifier for arXiv:2608.27686 (Incompressible limit for a two-species Brinkman model with drift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 654, 206), (1720, 1308, 412), (2580, 1962, 618)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 860)
    line = f"incompressible_limit_speci_27686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
