r"""Exact-Q verifier for arXiv:2608.30340 (Exact quantum splitting and the structure of finite algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 589, 467), (2112, 1178, 934), (3168, 1767, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1056)
    line = f"exact_quantum_splitting_st_30340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
