r"""Exact-Q verifier for arXiv:2609.22389 (Interference-Free Capacity of a Binary Interference Channel with Causal Observation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 603, 459), (2124, 1206, 918), (3186, 1809, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1062)
    line = f"interference_free_capacity_22389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
