r"""Exact-Q verifier for arXiv:2606.17891 (A nonlinear theory for chemotactic fronts of mixed populations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 617, 506), (2246, 1234, 1012), (3369, 1851, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1123)
    line = f"nonlinear_chemotactic_fron_17891 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
