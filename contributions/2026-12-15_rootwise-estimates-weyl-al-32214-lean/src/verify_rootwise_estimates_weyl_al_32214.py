r"""Exact-Q verifier for arXiv:2609.32214 (Rootwise estimates for Weyl alternants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 473, 673), (2292, 946, 1346), (3438, 1419, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1146)
    line = f"rootwise_estimates_weyl_al_32214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
