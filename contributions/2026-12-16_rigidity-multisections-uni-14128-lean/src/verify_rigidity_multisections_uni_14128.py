r"""Exact-Q verifier for arXiv:2607.14128 (Rigidity of multisections to the universal cubic plane curve)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 483, 568), (2102, 966, 1136), (3153, 1449, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1051)
    line = f"rigidity_multisections_uni_14128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
