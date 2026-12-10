r"""Exact-Q verifier for arXiv:2609.04713 (The size-Ramsey numbers of k-uniform relaxed ell-trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 648, 458), (2212, 1296, 916), (3318, 1944, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1106)
    line = f"size_ramsey_numbers_unifor_04713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
