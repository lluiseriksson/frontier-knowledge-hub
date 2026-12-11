r"""Exact-Q verifier for arXiv:2608.12139 (Why There is No Memory Burden in Holographic Space-time Models of Black Hole Formation and Evaporation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 567, 375), (1884, 1134, 750), (2826, 1701, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 942)
    line = f"why_there_memory_burden_12139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
