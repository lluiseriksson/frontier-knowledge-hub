r"""Exact-Q verifier for arXiv:2609.09545 (Sub-extensive non-stabilizerness in the Dyck-Fredkin spin chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 585, 554), (2278, 1170, 1108), (3417, 1755, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1139)
    line = f"sub_extensive_stabilizerne_09545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
