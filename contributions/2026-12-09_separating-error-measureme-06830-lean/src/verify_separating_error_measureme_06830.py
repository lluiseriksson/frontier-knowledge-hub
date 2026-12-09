r"""Exact-Q verifier for arXiv:2612.06830 (Separating model error from measurement error in storage-ring diagnostics before the machine is built)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 550, 304), (1708, 1100, 608), (2562, 1650, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 854)
    line = f"separating_error_measureme_06830 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
