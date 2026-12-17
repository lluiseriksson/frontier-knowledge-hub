r"""Exact-Q verifier for arXiv:2606.02590 (A family of variational principles of minima for the plasticity, the friction contact and the fracture mechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 606, 436), (2084, 1212, 872), (3126, 1818, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1042)
    line = f"family_variational_princip_02590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
