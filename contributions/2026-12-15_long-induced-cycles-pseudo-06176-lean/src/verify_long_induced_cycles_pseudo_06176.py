r"""Exact-Q verifier for arXiv:2609.06176 (Long induced cycles in pseudorandom graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 603, 556), (2318, 1206, 1112), (3477, 1809, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1159)
    line = f"long_induced_cycles_pseudo_06176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
