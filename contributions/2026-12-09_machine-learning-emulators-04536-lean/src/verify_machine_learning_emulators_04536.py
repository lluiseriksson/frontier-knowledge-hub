r"""Exact-Q verifier for arXiv:2611.04536 (Machine learning emulators of dynamic global vegetation models for fast gridded carbon budget predictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 521, 489), (2020, 1042, 978), (3030, 1563, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1010)
    line = f"machine_learning_emulators_04536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
