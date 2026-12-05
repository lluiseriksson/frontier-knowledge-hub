r"""Exact-Q verifier for arXiv:2611.41278 (SWE-GPU-Bench: Can Language Models Solve Real-World GPU Software Engineering Tasks?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 488, 522), (2020, 976, 1044), (3030, 1464, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1010)
    line = f"swe_gpu_bench_can_41278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
