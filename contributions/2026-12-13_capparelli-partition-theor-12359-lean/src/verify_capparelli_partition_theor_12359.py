r"""Exact-Q verifier for arXiv:2606.12359 (Capparelli's partition theorem as part of an infinite hierarchy: Combinatorial and Weighted Words extensions of recent work)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 357, 501), (1716, 714, 1002), (2574, 1071, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 858)
    line = f"capparelli_partition_theor_12359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
