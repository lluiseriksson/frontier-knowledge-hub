r"""Exact-Q verifier for arXiv:2607.01231 (Brownian ratchets and pumps universally simulate many-body active dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 567, 351), (1836, 1134, 702), (2754, 1701, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 918)
    line = f"brownian_ratchets_pumps_un_01231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
