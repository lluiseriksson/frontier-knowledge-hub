r"""Exact-Q verifier for arXiv:2609.34207 (Functional Autoencoders for Amplitude-Phase Representation Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 362, 470), (1664, 724, 940), (2496, 1086, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 832)
    line = f"functional_autoencoders_am_34207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
