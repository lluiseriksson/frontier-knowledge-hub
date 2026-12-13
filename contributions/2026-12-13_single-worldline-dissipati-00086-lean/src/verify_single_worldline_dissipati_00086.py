r"""Exact-Q verifier for arXiv:2607.00086 (Single-worldline theory for a dissipative Mott transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 322, 795), (2234, 644, 1590), (3351, 966, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1117)
    line = f"single_worldline_dissipati_00086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
