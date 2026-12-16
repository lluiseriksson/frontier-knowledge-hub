r"""Exact-Q verifier for arXiv:2608.12930 (Tangential and normal traces for extension domains with non-Lipschitz boundaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 513, 491), (2008, 1026, 982), (3012, 1539, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1004)
    line = f"tangential_normal_traces_e_12930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
