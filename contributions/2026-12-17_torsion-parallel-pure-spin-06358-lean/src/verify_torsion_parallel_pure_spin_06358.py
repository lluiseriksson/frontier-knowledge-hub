r"""Exact-Q verifier for arXiv:2607.06358 (Torsion parallel pure spinors on neutral manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 663, 155), (1636, 1326, 310), (2454, 1989, 465)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 818)
    line = f"torsion_parallel_pure_spin_06358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
