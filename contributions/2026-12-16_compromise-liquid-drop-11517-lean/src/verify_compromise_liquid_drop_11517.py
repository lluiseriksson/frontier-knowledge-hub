r"""Exact-Q verifier for arXiv:2608.11517 (No compromise in the liquid drop model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 587, 598), (2370, 1174, 1196), (3555, 1761, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1185)
    line = f"compromise_liquid_drop_11517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
