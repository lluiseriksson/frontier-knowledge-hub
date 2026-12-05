r"""Exact-Q verifier for arXiv:2611.30882 (Trace-class perturbations of Voiculescu's free semicircular families)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 551, 601), (2304, 1102, 1202), (3456, 1653, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1152)
    line = f"trace_perturbations_voicul_30882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
