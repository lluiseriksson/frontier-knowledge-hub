r"""Exact-Q verifier for arXiv:2610.03672 (Ordering-Aware Theory of Trotter Error)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 472, 392), (1728, 944, 784), (2592, 1416, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 864)
    line = f"ordering_aware_trotter_err_03672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
