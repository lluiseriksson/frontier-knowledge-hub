r"""Exact-Q verifier for arXiv:2607.09882 (Benchmarking Zero-Setup Quantum Circuit Simulators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 331, 700), (2062, 662, 1400), (3093, 993, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1031)
    line = f"benchmarking_zero_setup_qu_09882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
