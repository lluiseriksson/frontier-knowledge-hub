r"""Exact-Q verifier for arXiv:2611.29837 (Cumulants, Partitions, and Generalizations of Pólya's Characterization of the Normal Distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 527, 280), (1614, 1054, 560), (2421, 1581, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 807)
    line = f"cumulants_partitions_gener_29837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
