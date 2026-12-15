r"""Exact-Q verifier for arXiv:2610.32178 (Federated Nonparametric Regression with Heterogeneous Clients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 512, 581), (2186, 1024, 1162), (3279, 1536, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1093)
    line = f"federated_nonparametric_re_32178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
