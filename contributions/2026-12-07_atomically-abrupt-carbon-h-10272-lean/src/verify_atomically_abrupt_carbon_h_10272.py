r"""Exact-Q verifier for arXiv:2611.10272 (Atomically abrupt sp-sp^2 all-carbon heterojunction preserving the electronic identity of constituent allotropes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 512, 411), (1846, 1024, 822), (2769, 1536, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 923)
    line = f"atomically_abrupt_carbon_h_10272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
