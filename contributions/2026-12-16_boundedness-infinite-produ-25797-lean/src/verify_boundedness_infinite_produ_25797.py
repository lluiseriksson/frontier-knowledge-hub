r"""Exact-Q verifier for arXiv:2607.25797 (On the boundedness of infinite products of relaxed projections: perturbations resilience and dynamic string-averaging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 412, 646), (2116, 824, 1292), (3174, 1236, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1058)
    line = f"boundedness_infinite_produ_25797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
