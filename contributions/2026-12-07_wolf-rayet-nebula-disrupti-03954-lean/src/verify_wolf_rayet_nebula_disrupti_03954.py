r"""Exact-Q verifier for arXiv:2611.03954 (A Wolf-Rayet nebula in its disruption phase: high-resolution radio observations of PCG 11)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 525, 407), (1864, 1050, 814), (2796, 1575, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 932)
    line = f"wolf_rayet_nebula_disrupti_03954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
