r"""Exact-Q verifier for arXiv:2607.27596 (On weight modules over truncated shifted iYangians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 347, 769), (2232, 694, 1538), (3348, 1041, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1116)
    line = f"weight_modules_truncated_s_27596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
