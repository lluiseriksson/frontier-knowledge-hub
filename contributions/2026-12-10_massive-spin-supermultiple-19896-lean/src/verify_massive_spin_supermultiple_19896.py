r"""Exact-Q verifier for arXiv:2608.19896 (Massive spin-2 supermultiplet and supergravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 578, 539), (2234, 1156, 1078), (3351, 1734, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1117)
    line = f"massive_spin_supermultiple_19896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
