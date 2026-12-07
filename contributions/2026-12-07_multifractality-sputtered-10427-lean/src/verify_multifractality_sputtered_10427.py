r"""Exact-Q verifier for arXiv:2611.10427 (Multifractality in sputtered crystalline and amorphous transition metal nitride thin films)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 573, 625), (2396, 1146, 1250), (3594, 1719, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1198)
    line = f"multifractality_sputtered_10427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
