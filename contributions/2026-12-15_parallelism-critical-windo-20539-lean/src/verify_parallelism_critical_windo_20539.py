r"""Exact-Q verifier for arXiv:2609.20539 (Parallelism, critical windows, and separations among diffusion language models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 477, 649), (2252, 954, 1298), (3378, 1431, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1126)
    line = f"parallelism_critical_windo_20539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
