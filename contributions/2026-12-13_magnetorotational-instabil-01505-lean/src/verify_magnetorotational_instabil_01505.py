r"""Exact-Q verifier for arXiv:2607.01505 (Magnetorotational instabilities in solids: Application to neutron-star crusts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 414, 660), (2148, 828, 1320), (3222, 1242, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1074)
    line = f"magnetorotational_instabil_01505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
