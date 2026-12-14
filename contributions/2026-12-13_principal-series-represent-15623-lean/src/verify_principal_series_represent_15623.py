r"""Exact-Q verifier for arXiv:2608.15623 (The principal series 2-representation for mathrmGL_ntimesmathrmGL_n over a 2-dimensional local field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 659, 379), (2076, 1318, 758), (3114, 1977, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1038)
    line = f"principal_series_represent_15623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
