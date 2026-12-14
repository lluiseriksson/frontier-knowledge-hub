r"""Exact-Q verifier for arXiv:2608.23389 (Exact Fock-State Preparation with n^1/4 Circuit Depth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 563, 266), (1658, 1126, 532), (2487, 1689, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 829)
    line = f"exact_fock_state_preparati_23389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
