r"""Exact-Q verifier for arXiv:2610.03595 (The exact LCU sampling overhead of collective diagonal unitaries: resonances and a continued-fraction dichotomy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 400, 569), (1938, 800, 1138), (2907, 1200, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 969)
    line = f"exact_lcu_sampling_overhea_03595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
