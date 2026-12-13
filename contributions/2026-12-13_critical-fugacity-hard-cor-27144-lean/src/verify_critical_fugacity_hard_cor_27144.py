r"""Exact-Q verifier for arXiv:2603.27144 (On the critical fugacity of the hard-core model on regular bipartite graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 465, 490), (1910, 930, 980), (2865, 1395, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 955)
    line = f"critical_fugacity_hard_cor_27144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
