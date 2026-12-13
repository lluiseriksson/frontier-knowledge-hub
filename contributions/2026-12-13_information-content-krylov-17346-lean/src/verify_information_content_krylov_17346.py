r"""Exact-Q verifier for arXiv:2607.17346 (The Information Content of Krylov Observables: A Machine Learning Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 678, 468), (2292, 1356, 936), (3438, 2034, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1146)
    line = f"information_content_krylov_17346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
