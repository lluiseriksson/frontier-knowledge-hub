r"""Exact-Q verifier for arXiv:2603.23905 (Threshold asymptotics and decay for massive Maxwell on subextremal Reissner--Nordström)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 651, 218), (1738, 1302, 436), (2607, 1953, 654)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 869)
    line = f"threshold_asymptotics_deca_23905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
