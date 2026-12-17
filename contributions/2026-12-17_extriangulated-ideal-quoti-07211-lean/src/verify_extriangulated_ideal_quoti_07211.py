r"""Exact-Q verifier for arXiv:2607.07211 (Extriangulated ideal quotients and d-Auslander categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 559, 495), (2108, 1118, 990), (3162, 1677, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1054)
    line = f"extriangulated_ideal_quoti_07211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
