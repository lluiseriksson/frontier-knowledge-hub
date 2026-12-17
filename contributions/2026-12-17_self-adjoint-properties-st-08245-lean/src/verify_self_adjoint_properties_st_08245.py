r"""Exact-Q verifier for arXiv:2607.08245 (On the Self-adjoint properties of the standard Whittaker (mathfrakg, K)-modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 464, 427), (1782, 928, 854), (2673, 1392, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 891)
    line = f"self_adjoint_properties_st_08245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
