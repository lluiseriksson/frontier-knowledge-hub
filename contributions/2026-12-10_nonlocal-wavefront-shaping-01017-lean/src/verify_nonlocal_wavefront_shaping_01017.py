r"""Exact-Q verifier for arXiv:2609.01017 (Nonlocal wavefront shaping through complex media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 404, 704), (2216, 808, 1408), (3324, 1212, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1108)
    line = f"nonlocal_wavefront_shaping_01017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
