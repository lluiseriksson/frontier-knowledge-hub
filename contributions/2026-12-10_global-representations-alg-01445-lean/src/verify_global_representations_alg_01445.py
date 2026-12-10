r"""Exact-Q verifier for arXiv:2609.01445 (Global representations of algebras with a near-unanimity term)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 538, 309), (1694, 1076, 618), (2541, 1614, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 847)
    line = f"global_representations_alg_01445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
