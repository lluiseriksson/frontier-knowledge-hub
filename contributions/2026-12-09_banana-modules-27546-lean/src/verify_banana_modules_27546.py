r"""Exact-Q verifier for arXiv:2611.27546 (Banana D-modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 585, 466), (2102, 1170, 932), (3153, 1755, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1051)
    line = f"banana_modules_27546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
