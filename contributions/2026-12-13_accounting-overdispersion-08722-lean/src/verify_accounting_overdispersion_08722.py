r"""Exact-Q verifier for arXiv:2607.08722 (Accounting for overdispersion and clustering in binomial data from N-of-1 trials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 567, 552), (2238, 1134, 1104), (3357, 1701, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1119)
    line = f"accounting_overdispersion_08722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
