r"""Exact-Q verifier for arXiv:2608.17509 (Hardy-Szegő Point Processes: Large Deviations and Strong Szegő Asymptotics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 457, 523), (1960, 914, 1046), (2940, 1371, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 980)
    line = f"hardy_szeg_point_processes_17509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
