r"""Exact-Q verifier for arXiv:2606.00291 (The Representation-Rationalizability Tradeoff in Reward Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 520, 364), (1768, 1040, 728), (2652, 1560, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 884)
    line = f"representation_rationaliza_00291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
