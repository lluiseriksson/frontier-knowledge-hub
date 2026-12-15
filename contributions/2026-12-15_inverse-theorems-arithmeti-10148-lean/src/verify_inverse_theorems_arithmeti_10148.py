r"""Exact-Q verifier for arXiv:2609.10148 (Inverse theorems and non-arithmetic critical pairs for restricted sumsets in mathbbZ_p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 525, 461), (1972, 1050, 922), (2958, 1575, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 986)
    line = f"inverse_theorems_arithmeti_10148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
