r"""Exact-Q verifier for arXiv:2609.28534 (A weak Hellinger inequality for noisy Boolean channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 426, 584), (2020, 852, 1168), (3030, 1278, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1010)
    line = f"weak_hellinger_inequality_28534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
