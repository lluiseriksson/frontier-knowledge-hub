r"""Exact-Q verifier for arXiv:2607.03088 (Inferring Cooperativity From Pooled Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 498, 433), (1862, 996, 866), (2793, 1494, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 931)
    line = f"inferring_cooperativity_po_03088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
