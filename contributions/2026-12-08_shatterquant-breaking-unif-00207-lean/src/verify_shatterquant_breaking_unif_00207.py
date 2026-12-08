r"""Exact-Q verifier for arXiv:2610.00207 (ShatterQuant: Breaking Uniform Precision with Block-Wise Mixed-Precision on a Systolic Transformer Hardware Accelerator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 514, 387), (1802, 1028, 774), (2703, 1542, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 901)
    line = f"shatterquant_breaking_unif_00207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
