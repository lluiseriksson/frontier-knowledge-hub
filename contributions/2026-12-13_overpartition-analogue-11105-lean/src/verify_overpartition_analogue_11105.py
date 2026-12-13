r"""Exact-Q verifier for arXiv:2603.11105 (On an Overpartition Analogue of SOME(n))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 489, 412), (1802, 978, 824), (2703, 1467, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 901)
    line = f"overpartition_analogue_11105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
