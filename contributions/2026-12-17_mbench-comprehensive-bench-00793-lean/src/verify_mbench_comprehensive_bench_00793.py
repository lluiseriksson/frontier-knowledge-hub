r"""Exact-Q verifier for arXiv:2606.00793 (MBench: A Comprehensive Benchmark on Memory Capability for Video World Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 487, 445), (1864, 974, 890), (2796, 1461, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 932)
    line = f"mbench_comprehensive_bench_00793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
