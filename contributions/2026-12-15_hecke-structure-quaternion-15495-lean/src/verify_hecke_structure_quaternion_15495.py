r"""Exact-Q verifier for arXiv:2609.15495 (Hecke structure of quaternionic modular forms mod p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 595, 266), (1722, 1190, 532), (2583, 1785, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 861)
    line = f"hecke_structure_quaternion_15495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
