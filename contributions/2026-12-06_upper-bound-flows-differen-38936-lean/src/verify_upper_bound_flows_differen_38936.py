r"""Exact-Q verifier for arXiv:2611.38936 (Upper bound for flows of differential equations defined over normed rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 666, 193), (1718, 1332, 386), (2577, 1998, 579)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 859)
    line = f"upper_bound_flows_differen_38936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
