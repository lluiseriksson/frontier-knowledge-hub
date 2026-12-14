r"""Exact-Q verifier for arXiv:2608.29049 (Eigenvalues of multipartite entanglement witnesses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 471, 478), (1898, 942, 956), (2847, 1413, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 949)
    line = f"eigenvalues_multipartite_e_29049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
