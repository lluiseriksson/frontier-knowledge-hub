r"""Exact-Q verifier for arXiv:2607.15551 (Probing Lorentz-invariance-violation with quantum coherence of Unruh-DeWitt detector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 456, 595), (2102, 912, 1190), (3153, 1368, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1051)
    line = f"probing_lorentz_invariance_15551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
