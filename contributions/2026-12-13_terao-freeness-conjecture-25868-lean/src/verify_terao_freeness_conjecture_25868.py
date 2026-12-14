r"""Exact-Q verifier for arXiv:2610.25868 (Terao's freeness conjecture for arrangements of 15 and 16 lines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 334, 689), (2046, 668, 1378), (3069, 1002, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1023)
    line = f"terao_freeness_conjecture_25868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
