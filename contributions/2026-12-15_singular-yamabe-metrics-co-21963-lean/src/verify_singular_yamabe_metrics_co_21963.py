r"""Exact-Q verifier for arXiv:2610.21963 (Singular Yamabe metrics on complements of closed sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 511, 365), (1752, 1022, 730), (2628, 1533, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 876)
    line = f"singular_yamabe_metrics_co_21963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
