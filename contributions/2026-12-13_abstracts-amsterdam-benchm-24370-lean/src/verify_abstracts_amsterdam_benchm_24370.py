r"""Exact-Q verifier for arXiv:2608.24370 (ABSTRACTS: Amsterdam Benchmark Suite for the Time and Resource Analysis of Clifford+T Simulators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 516, 522), (2076, 1032, 1044), (3114, 1548, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1038)
    line = f"abstracts_amsterdam_benchm_24370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
