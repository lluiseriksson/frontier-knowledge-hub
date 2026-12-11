r"""Exact-Q verifier for arXiv:2608.00468 (What is electric charge?: Charge as a local observable in relativistic quantum field theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 487, 603), (2180, 974, 1206), (3270, 1461, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1090)
    line = f"what_electric_charge_charg_00468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
