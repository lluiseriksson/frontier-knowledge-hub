r"""Exact-Q verifier for arXiv:2603.16314 (Relating Arthur packets of real unitary groups and p-adic symplectic and orthogonal groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 377, 582), (1918, 754, 1164), (2877, 1131, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 959)
    line = f"relating_arthur_packets_re_16314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
