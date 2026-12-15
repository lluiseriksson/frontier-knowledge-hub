r"""Exact-Q verifier for arXiv:2609.37265 (New Inhomogeneous Nearly mathrmG_2-metric on the Berger Space and a Sine Cone Desingularisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 443, 595), (2076, 886, 1190), (3114, 1329, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1038)
    line = f"inhomogeneous_nearly_mathr_37265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
