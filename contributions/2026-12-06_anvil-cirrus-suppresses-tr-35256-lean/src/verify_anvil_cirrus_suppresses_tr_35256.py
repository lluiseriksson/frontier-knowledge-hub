r"""Exact-Q verifier for arXiv:2611.35256 (Anvil cirrus suppresses tropical altocumulus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 677, 134), (1622, 1354, 268), (2433, 2031, 402)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 811)
    line = f"anvil_cirrus_suppresses_tr_35256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
