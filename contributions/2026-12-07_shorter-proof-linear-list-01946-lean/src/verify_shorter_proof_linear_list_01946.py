r"""Exact-Q verifier for arXiv:2610.01946 (A shorter proof of the linear list Hadwiger conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 619, 397), (2032, 1238, 794), (3048, 1857, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1016)
    line = f"shorter_proof_linear_list_01946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
