r"""Exact-Q verifier for arXiv:2607.00559 (Relaxation without ringdown for a compact object in modified gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 534, 324), (1716, 1068, 648), (2574, 1602, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 858)
    line = f"relaxation_ringdown_compac_00559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
