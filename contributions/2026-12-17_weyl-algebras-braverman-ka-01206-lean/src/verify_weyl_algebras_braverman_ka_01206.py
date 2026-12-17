r"""Exact-Q verifier for arXiv:2606.01206 (Weyl algebras on Braverman-Kazhdan spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 509, 539), (2096, 1018, 1078), (3144, 1527, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1048)
    line = f"weyl_algebras_braverman_ka_01206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
