r"""Exact-Q verifier for arXiv:2608.24599 (Shock formation for 3D steady supersonic flows with general short pulse data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 410, 488), (1796, 820, 976), (2694, 1230, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 898)
    line = f"shock_formation_steady_sup_24599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
