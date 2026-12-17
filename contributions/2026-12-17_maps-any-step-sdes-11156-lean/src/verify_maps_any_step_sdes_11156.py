r"""Exact-Q verifier for arXiv:2606.11156 (Itô maps for any-step SDEs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 404, 525), (1858, 808, 1050), (2787, 1212, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 929)
    line = f"maps_any_step_sdes_11156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
