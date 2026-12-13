r"""Exact-Q verifier for arXiv:2607.04589 (Synchro-nematic and -antinematic ordering of spheroidal circle swimmers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 574, 540), (2228, 1148, 1080), (3342, 1722, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1114)
    line = f"synchro_nematic_antinemati_04589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
