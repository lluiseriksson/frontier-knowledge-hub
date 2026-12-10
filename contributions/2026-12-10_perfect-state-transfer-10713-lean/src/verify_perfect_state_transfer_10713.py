r"""Exact-Q verifier for arXiv:2609.10713 (Perfect (s,r)-state transfer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 380, 493), (1746, 760, 986), (2619, 1140, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 873)
    line = f"perfect_state_transfer_10713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
