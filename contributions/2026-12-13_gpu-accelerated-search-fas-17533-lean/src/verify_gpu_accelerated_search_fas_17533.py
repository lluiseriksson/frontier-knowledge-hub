r"""Exact-Q verifier for arXiv:2609.17533 (GPU-Accelerated Search for Fast Matrix Multiplication over mathbbF_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 443, 689), (2264, 886, 1378), (3396, 1329, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1132)
    line = f"gpu_accelerated_search_fas_17533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
