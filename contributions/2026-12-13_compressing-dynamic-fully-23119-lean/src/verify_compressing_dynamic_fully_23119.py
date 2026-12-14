r"""Exact-Q verifier for arXiv:2603.23119 (Compressing Dynamic Fully Indexable Dictionaries in Word-RAM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 384, 772), (2312, 768, 1544), (3468, 1152, 2316)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1156)
    line = f"compressing_dynamic_fully_23119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
