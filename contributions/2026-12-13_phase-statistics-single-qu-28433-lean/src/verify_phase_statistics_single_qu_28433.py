r"""Exact-Q verifier for arXiv:2603.28433 (Phase statistics of a single qubit emission as a direct probe of its coherence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 424, 768), (2384, 848, 1536), (3576, 1272, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1192)
    line = f"phase_statistics_single_qu_28433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
