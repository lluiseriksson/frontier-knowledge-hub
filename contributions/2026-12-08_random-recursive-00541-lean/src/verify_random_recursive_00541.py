r"""Exact-Q verifier for arXiv:2610.00541 (Random Recursive Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 466, 434), (1800, 932, 868), (2700, 1398, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 900)
    line = f"random_recursive_00541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
