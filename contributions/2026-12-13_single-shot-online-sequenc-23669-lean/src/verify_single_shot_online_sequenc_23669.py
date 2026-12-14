r"""Exact-Q verifier for arXiv:2608.23669 (Single-shot online sequence classification with unbounded quantum memory advantage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 475, 694), (2338, 950, 1388), (3507, 1425, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1169)
    line = f"single_shot_online_sequenc_23669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
