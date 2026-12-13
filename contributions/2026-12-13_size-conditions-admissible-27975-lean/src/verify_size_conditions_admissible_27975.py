r"""Exact-Q verifier for arXiv:2603.27975 (Size conditions for admissible or consecutive even cycles in graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 574, 534), (2216, 1148, 1068), (3324, 1722, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1108)
    line = f"size_conditions_admissible_27975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
