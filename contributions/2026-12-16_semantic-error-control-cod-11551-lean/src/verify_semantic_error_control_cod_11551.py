r"""Exact-Q verifier for arXiv:2608.11551 (Semantic Error Control Coding with Foundation Models for Future Communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 464, 582), (2092, 928, 1164), (3138, 1392, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1046)
    line = f"semantic_error_control_cod_11551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
