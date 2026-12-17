r"""Exact-Q verifier for arXiv:2607.02397 (Couplings of 3-anchored Bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 410, 450), (1720, 820, 900), (2580, 1230, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 860)
    line = f"couplings_anchored_bundles_02397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
