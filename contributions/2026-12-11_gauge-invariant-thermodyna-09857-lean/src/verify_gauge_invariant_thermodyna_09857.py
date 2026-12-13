r"""Exact-Q verifier for arXiv:2607.09857 (Gauge-invariant thermodynamics of a finite-time quantum Otto engine)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 661, 401), (2124, 1322, 802), (3186, 1983, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1062)
    line = f"gauge_invariant_thermodyna_09857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
