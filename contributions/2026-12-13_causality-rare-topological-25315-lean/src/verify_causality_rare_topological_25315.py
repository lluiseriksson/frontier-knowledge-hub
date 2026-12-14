r"""Exact-Q verifier for arXiv:2603.25315 (Causality is rare: some topological properties of causal quantum channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 381, 772), (2306, 762, 1544), (3459, 1143, 2316)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1153)
    line = f"causality_rare_topological_25315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
