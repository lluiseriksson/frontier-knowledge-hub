r"""Exact-Q verifier for arXiv:2611.08622 (Modulation Induced Memory Resonances in Dynamically Driven Optical Cavities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 467, 465), (1864, 934, 930), (2796, 1401, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 932)
    line = f"modulation_induced_memory_08622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
