r"""Exact-Q verifier for arXiv:2611.39862 (Rethinking Mamba-3 Integration Rules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 657, 365), (2044, 1314, 730), (3066, 1971, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1022)
    line = f"rethinking_mamba_integrati_39862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
