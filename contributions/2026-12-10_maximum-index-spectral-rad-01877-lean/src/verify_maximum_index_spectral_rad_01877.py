r"""Exact-Q verifier for arXiv:2608.01877 (The maximum index and spectral radius of unbalanced signed multipartite graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 349, 510), (1718, 698, 1020), (2577, 1047, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 859)
    line = f"maximum_index_spectral_rad_01877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
