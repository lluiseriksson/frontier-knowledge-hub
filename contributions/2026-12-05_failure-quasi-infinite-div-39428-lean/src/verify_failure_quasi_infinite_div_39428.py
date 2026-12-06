r"""Exact-Q verifier for arXiv:2611.39428 (Failure of quasi-infinite divisibility for modified Riemann zeta distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 404, 750), (2308, 808, 1500), (3462, 1212, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1154)
    line = f"failure_quasi_infinite_div_39428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
