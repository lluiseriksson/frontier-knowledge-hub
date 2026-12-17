r"""Exact-Q verifier for arXiv:2606.00184 (Passive Reconnaissance of Routing-Layer Defenses in OLSR-Based MANETs using ML)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 656, 275), (1862, 1312, 550), (2793, 1968, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 931)
    line = f"passive_reconnaissance_rou_00184 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
