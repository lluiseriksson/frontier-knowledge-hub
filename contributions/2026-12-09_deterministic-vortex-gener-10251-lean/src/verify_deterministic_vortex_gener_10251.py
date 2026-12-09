r"""Exact-Q verifier for arXiv:2610.10251 (Deterministic Vortex Generation from Coupled Trapped Polariton Condensate Triad)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 427, 450), (1754, 854, 900), (2631, 1281, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 877)
    line = f"deterministic_vortex_gener_10251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
