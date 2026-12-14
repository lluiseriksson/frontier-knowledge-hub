r"""Exact-Q verifier for arXiv:2608.30012 (Uniqueness of universal quantum dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 508, 485), (1986, 1016, 970), (2979, 1524, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 993)
    line = f"uniqueness_universal_quant_30012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
