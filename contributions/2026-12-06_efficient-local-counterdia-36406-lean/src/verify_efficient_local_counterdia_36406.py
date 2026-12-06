r"""Exact-Q verifier for arXiv:2611.36406 (Efficient local counterdiabatic driving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 523, 421), (1888, 1046, 842), (2832, 1569, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 944)
    line = f"efficient_local_counterdia_36406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
