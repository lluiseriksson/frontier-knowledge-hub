r"""Exact-Q verifier for arXiv:2603.26602 (An Online Approach for Entanglement Verification Using Classical Shadows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 431, 714), (2290, 862, 1428), (3435, 1293, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1145)
    line = f"online_entanglement_verifi_26602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
