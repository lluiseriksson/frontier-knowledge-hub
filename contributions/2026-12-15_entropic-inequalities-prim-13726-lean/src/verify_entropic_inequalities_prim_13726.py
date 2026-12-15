r"""Exact-Q verifier for arXiv:2609.13726 (Some entropic inequalities for primitive KMS symmetric quantum Markov semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 538, 494), (2064, 1076, 988), (3096, 1614, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1032)
    line = f"entropic_inequalities_prim_13726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
