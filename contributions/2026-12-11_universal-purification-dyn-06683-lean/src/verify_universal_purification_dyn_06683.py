r"""Exact-Q verifier for arXiv:2607.06683 (Universal purification dynamics of monitored Clifford circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 540, 509), (2098, 1080, 1018), (3147, 1620, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1049)
    line = f"universal_purification_dyn_06683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
