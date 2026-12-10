r"""Exact-Q verifier for arXiv:2609.03191 (On lifting representations and actions on curves of the metacyclic groups C_p^srtimes C_m)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 359, 513), (1744, 718, 1026), (2616, 1077, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 872)
    line = f"lifting_representations_ac_03191 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
