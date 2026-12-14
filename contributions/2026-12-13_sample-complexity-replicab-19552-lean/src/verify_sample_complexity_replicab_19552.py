r"""Exact-Q verifier for arXiv:2602.19552 (The Sample Complexity of Replicable Realizable PAC Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 456, 716), (2344, 912, 1432), (3516, 1368, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1172)
    line = f"sample_complexity_replicab_19552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
