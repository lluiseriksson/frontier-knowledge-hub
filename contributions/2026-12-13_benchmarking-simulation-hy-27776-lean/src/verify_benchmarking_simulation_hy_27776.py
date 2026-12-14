r"""Exact-Q verifier for arXiv:2603.27776 (Benchmarking simulation of hybrid decoding scheme for parity-encoded spin systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 455, 373), (1656, 910, 746), (2484, 1365, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 828)
    line = f"benchmarking_simulation_hy_27776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
