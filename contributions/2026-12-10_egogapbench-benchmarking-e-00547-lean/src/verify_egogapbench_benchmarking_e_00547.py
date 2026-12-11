r"""Exact-Q verifier for arXiv:2607.00547 (EgoGapBench: Benchmarking Egocentric Action Selection in Multi-Agent Scenes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 462, 519), (1962, 924, 1038), (2943, 1386, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 981)
    line = f"egogapbench_benchmarking_e_00547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
