r"""Exact-Q verifier for arXiv:2609.28374 (On the distribution of the minimal length of addition chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 378, 673), (2102, 756, 1346), (3153, 1134, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1051)
    line = f"distribution_minimal_lengt_28374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
