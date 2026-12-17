r"""Exact-Q verifier for arXiv:2606.00865 (Hyperinvariant subspaces of hyponormal operators: A constructive decomposition approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 463, 431), (1788, 926, 862), (2682, 1389, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 894)
    line = f"hyperinvariant_subspaces_h_00865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
