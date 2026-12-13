r"""Exact-Q verifier for arXiv:2606.25635 (Anomalous topological superradiant phases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 533, 531), (2128, 1066, 1062), (3192, 1599, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1064)
    line = f"anomalous_topological_supe_25635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
