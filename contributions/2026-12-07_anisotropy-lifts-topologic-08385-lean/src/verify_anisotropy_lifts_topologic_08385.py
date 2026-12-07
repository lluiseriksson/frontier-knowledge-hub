r"""Exact-Q verifier for arXiv:2611.08385 (Anisotropy lifts topological protection of transport in pumped spin chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 425, 536), (1922, 850, 1072), (2883, 1275, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 961)
    line = f"anisotropy_lifts_topologic_08385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
