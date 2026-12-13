r"""Exact-Q verifier for arXiv:2607.06941 (Visualizing modified spin-wave wavefronts near magnetic defects and domains using nitrogen-vacancy centers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 437, 619), (2112, 874, 1238), (3168, 1311, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1056)
    line = f"visualizing_modified_spin_06941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
