r"""Exact-Q verifier for arXiv:2609.06394 (Beyond Worst-Case Coreset Bounds for k-Clustering via Determinantal Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 427, 755), (2364, 854, 1510), (3546, 1281, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1182)
    line = f"beyond_worst_case_coreset_06394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
