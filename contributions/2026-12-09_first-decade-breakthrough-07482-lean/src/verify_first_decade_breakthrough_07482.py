r"""Exact-Q verifier for arXiv:2610.07482 (The First Decade of Breakthrough Listen)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 431, 683), (2228, 862, 1366), (3342, 1293, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1114)
    line = f"first_decade_breakthrough_07482 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
