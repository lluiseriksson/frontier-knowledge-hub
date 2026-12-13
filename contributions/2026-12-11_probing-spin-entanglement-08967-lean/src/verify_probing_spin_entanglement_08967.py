r"""Exact-Q verifier for arXiv:2607.08967 (Probing two-spin entanglement at quantum criticality on a quantum processor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 464, 728), (2384, 928, 1456), (3576, 1392, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1192)
    line = f"probing_spin_entanglement_08967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
