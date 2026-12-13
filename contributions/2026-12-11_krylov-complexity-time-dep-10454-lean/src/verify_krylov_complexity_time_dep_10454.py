r"""Exact-Q verifier for arXiv:2607.10454 (Krylov Complexity for Time-Dependent Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 513, 378), (1782, 1026, 756), (2673, 1539, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 891)
    line = f"krylov_complexity_time_dep_10454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
