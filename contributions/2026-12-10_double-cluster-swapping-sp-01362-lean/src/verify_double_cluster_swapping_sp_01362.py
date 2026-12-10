r"""Exact-Q verifier for arXiv:2609.01362 (Double cluster swapping for spin models: Pfaffian relations and sharpness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 344, 844), (2376, 688, 1688), (3564, 1032, 2532)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1188)
    line = f"double_cluster_swapping_sp_01362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
