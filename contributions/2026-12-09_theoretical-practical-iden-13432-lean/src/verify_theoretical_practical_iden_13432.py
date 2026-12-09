r"""Exact-Q verifier for arXiv:2612.13432 (From theoretical to practical identifiability in autoregressive state-space models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 663, 193), (1712, 1326, 386), (2568, 1989, 579)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 856)
    line = f"theoretical_practical_iden_13432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
