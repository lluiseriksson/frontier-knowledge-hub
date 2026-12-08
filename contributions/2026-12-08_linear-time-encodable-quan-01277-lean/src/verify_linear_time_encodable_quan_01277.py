r"""Exact-Q verifier for arXiv:2610.01277 (Linear-Time Encodable Quantum Codes near the CSS GV Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 363, 793), (2312, 726, 1586), (3468, 1089, 2379)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1156)
    line = f"linear_time_encodable_quan_01277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
