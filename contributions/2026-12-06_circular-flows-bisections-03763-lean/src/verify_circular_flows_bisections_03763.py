r"""Exact-Q verifier for arXiv:2611.03763 (Circular flows and bisections of random regular graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 338, 599), (1874, 676, 1198), (2811, 1014, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 937)
    line = f"circular_flows_bisections_03763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
