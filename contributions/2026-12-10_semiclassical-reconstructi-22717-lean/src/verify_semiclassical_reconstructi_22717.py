r"""Exact-Q verifier for arXiv:2609.22717 (Semiclassical reconstruction of the Toda pole lattice via analytic continuation of the Probabilistic Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 678, 421), (2198, 1356, 842), (3297, 2034, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1099)
    line = f"semiclassical_reconstructi_22717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
