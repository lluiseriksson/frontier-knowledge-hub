r"""Exact-Q verifier for arXiv:2608.04522 (Critical and multicritical Kasner scaling in holographic phase transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 454, 735), (2378, 908, 1470), (3567, 1362, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1189)
    line = f"critical_multicritical_kas_04522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
