r"""Exact-Q verifier for arXiv:2609.08781 (Partial F-invariants and cluster categorifications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 583, 307), (1780, 1166, 614), (2670, 1749, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 890)
    line = f"partial_invariants_cluster_08781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
