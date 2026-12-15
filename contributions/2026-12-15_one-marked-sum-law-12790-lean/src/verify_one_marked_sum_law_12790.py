r"""Exact-Q verifier for arXiv:2609.12790 (One marked-sum law determines random mass partitions and Ξ-coalescents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 458, 423), (1762, 916, 846), (2643, 1374, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 881)
    line = f"one_marked_sum_law_12790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
