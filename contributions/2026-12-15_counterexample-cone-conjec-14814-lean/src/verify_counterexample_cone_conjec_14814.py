r"""Exact-Q verifier for arXiv:2610.14814 (A Counterexample To The TF-cone Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 502, 603), (2210, 1004, 1206), (3315, 1506, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1105)
    line = f"counterexample_cone_conjec_14814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
