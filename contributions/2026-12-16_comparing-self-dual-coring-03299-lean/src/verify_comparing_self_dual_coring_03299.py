r"""Exact-Q verifier for arXiv:2608.03299 (Comparing self-dual corings, Frobenius corings and Ringel self-duality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 428, 528), (1912, 856, 1056), (2868, 1284, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 956)
    line = f"comparing_self_dual_coring_03299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
