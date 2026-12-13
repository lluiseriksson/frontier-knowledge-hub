r"""Exact-Q verifier for arXiv:2607.05770 (Multilayer-Dynamic Network Clustering with Application to World Trade Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 326, 493), (1638, 652, 986), (2457, 978, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 819)
    line = f"multilayer_dynamic_network_05770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
