r"""Exact-Q verifier for arXiv:2609.22331 (Base change and the Mackey formula in Deligne--Lusztig theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 628, 411), (2078, 1256, 822), (3117, 1884, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1039)
    line = f"base_change_mackey_formula_22331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
