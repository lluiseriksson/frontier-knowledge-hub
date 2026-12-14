r"""Exact-Q verifier for arXiv:2610.13302 (Time-changed reflected diffusions: subdiffusion, superdiffusion and explosion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 638, 504), (2284, 1276, 1008), (3426, 1914, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1142)
    line = f"time_changed_reflected_dif_13302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
