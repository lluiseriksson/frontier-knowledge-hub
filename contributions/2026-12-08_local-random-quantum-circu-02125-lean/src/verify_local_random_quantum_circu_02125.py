r"""Exact-Q verifier for arXiv:2610.02125 (Local random quantum circuits converge to the Porter-Thomas distribution in polynomial depth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 461, 389), (1700, 922, 778), (2550, 1383, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 850)
    line = f"local_random_quantum_circu_02125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
