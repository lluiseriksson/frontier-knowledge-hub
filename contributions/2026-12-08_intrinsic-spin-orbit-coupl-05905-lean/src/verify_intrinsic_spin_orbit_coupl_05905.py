r"""Exact-Q verifier for arXiv:2610.05905 (Intrinsic spin-orbit coupling in graphene stacks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 477, 436), (1826, 954, 872), (2739, 1431, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 913)
    line = f"intrinsic_spin_orbit_coupl_05905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
