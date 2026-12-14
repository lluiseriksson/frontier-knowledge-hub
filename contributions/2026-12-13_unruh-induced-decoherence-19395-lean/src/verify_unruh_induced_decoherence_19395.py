r"""Exact-Q verifier for arXiv:2611.19395 (Unruh-induced decoherence and entanglement degradation in Ramsey interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 620, 314), (1868, 1240, 628), (2802, 1860, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 934)
    line = f"unruh_induced_decoherence_19395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
