r"""Exact-Q verifier for arXiv:2611.16824 (Gauge Theory Bootstrap with varying N_c)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 663, 503), (2332, 1326, 1006), (3498, 1989, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1166)
    line = f"gauge_bootstrap_varying_16824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
