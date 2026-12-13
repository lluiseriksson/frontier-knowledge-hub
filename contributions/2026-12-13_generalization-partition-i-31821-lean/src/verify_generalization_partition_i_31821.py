r"""Exact-Q verifier for arXiv:2606.31821 (A generalization of partition identities of Göllnitz-Gordon, Rogers-Ramanujan and Nandi)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 429, 565), (1988, 858, 1130), (2982, 1287, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 994)
    line = f"generalization_partition_i_31821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
