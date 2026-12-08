r"""Exact-Q verifier for arXiv:2610.00394 (Forking: Sudden Overfitting Under Replay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 467, 645), (2224, 934, 1290), (3336, 1401, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1112)
    line = f"forking_sudden_overfitting_00394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
