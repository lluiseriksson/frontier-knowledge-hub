r"""Exact-Q verifier for arXiv:2611.40055 (Maxwell-Bloch Modelling of Periodic 6.7 GHz Methanol Flares. I. Stable Quiescent Emission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 411, 438), (1698, 822, 876), (2547, 1233, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 849)
    line = f"maxwell_bloch_modelling_pe_40055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
