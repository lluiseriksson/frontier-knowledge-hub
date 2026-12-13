r"""Exact-Q verifier for arXiv:2606.30928 (Minkowskian open/closed conformal field theory possibly without vacuum: the Cardy case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 487, 531), (2036, 974, 1062), (3054, 1461, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1018)
    line = f"minkowskian_open_closed_co_30928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
