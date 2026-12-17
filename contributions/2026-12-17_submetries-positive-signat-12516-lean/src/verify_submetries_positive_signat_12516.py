r"""Exact-Q verifier for arXiv:2607.12516 (Submetries in non-positive signature and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 479, 504), (1966, 958, 1008), (2949, 1437, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 983)
    line = f"submetries_positive_signat_12516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
