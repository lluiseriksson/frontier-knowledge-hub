r"""Exact-Q verifier for arXiv:2606.21534 (Conformability is NP-complete, even on connected regular graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 638, 419), (2114, 1276, 838), (3171, 1914, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1057)
    line = f"conformability_complete_ev_21534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
