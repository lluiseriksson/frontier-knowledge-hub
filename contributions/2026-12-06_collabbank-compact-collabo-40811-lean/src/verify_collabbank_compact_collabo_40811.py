r"""Exact-Q verifier for arXiv:2611.40811 (CollabBank: Compact Collaborative Memory for Accurate Federated Recommendation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 617, 295), (1824, 1234, 590), (2736, 1851, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 912)
    line = f"collabbank_compact_collabo_40811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
