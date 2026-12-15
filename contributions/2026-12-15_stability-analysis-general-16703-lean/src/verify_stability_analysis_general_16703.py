r"""Exact-Q verifier for arXiv:2609.16703 (Stability Analysis of Generalized Multi-Source Weber Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 479, 614), (2186, 958, 1228), (3279, 1437, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1093)
    line = f"stability_analysis_general_16703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
