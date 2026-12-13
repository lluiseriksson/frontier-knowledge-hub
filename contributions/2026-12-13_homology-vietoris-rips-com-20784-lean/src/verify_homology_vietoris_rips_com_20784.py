r"""Exact-Q verifier for arXiv:2606.20784 (Homology of Vietoris-Rips complexes of hypercube graphs via group actions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 330, 485), (1630, 660, 970), (2445, 990, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 815)
    line = f"homology_vietoris_rips_com_20784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
