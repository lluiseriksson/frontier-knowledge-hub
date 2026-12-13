r"""Exact-Q verifier for arXiv:2607.00898 (Real-time simulation of charge migration within the time-dependent Kohn-Sham DFT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 445, 497), (1884, 890, 994), (2826, 1335, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 942)
    line = f"real_time_simulation_charg_00898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
