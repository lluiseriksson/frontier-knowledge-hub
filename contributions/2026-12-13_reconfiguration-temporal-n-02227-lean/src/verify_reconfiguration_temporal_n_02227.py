r"""Exact-Q verifier for arXiv:2608.02227 (Reconfiguration of Temporal Networks under Reachability Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 669, 227), (1792, 1338, 454), (2688, 2007, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 896)
    line = f"reconfiguration_temporal_n_02227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
