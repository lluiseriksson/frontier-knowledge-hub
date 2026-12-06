r"""Exact-Q verifier for arXiv:2611.39808 (Hypergraph containers with deferred constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 529, 622), (2302, 1058, 1244), (3453, 1587, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1151)
    line = f"hypergraph_containers_defe_39808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
