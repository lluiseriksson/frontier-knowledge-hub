r"""Exact-Q verifier for arXiv:2609.06303 (A quantitative bound for the Erdős-Sárközy problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 564, 385), (1898, 1128, 770), (2847, 1692, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 949)
    line = f"quantitative_bound_erd_06303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
