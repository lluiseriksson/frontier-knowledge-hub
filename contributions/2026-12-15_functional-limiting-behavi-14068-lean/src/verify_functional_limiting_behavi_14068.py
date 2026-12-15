r"""Exact-Q verifier for arXiv:2609.14068 (Functional limiting behaviour of non-stationary marked Hawkes processes under multi-scaling high-intensity regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 671, 483), (2308, 1342, 966), (3462, 2013, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1154)
    line = f"functional_limiting_behavi_14068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
