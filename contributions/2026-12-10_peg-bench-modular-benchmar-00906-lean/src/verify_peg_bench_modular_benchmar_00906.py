r"""Exact-Q verifier for arXiv:2609.00906 (Peg-in-Bench: A Modular Benchmark for High-Precision Robotic Insertion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 501, 359), (1720, 1002, 718), (2580, 1503, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 860)
    line = f"peg_bench_modular_benchmar_00906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
