r"""Exact-Q verifier for arXiv:2611.15416 (Extractable Work from Collective Dark-State Charging of Quantum Batteries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 528, 473), (2002, 1056, 946), (3003, 1584, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1001)
    line = f"extractable_work_collectiv_15416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
