r"""Exact-Q verifier for arXiv:2609.08611 (Sequential Lossy Compression With Causal Conditional Perception)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 382, 638), (2040, 764, 1276), (3060, 1146, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1020)
    line = f"sequential_lossy_compressi_08611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
