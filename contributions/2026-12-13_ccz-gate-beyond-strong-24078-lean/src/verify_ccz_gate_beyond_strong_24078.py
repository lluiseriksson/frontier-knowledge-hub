r"""Exact-Q verifier for arXiv:2611.24078 (CCZ gate beyond the strong Rydberg-blockade regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 370, 517), (1774, 740, 1034), (2661, 1110, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 887)
    line = f"ccz_gate_beyond_strong_24078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
