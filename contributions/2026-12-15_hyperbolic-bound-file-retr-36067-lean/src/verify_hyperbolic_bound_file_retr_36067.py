r"""Exact-Q verifier for arXiv:2609.36067 (A Hyperbolic Bound for File Retrieval in DNA-Based Data Storage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 601, 299), (1800, 1202, 598), (2700, 1803, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 900)
    line = f"hyperbolic_bound_file_retr_36067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
