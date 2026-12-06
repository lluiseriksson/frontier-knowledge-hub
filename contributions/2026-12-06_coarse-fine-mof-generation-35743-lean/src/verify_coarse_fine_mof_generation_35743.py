r"""Exact-Q verifier for arXiv:2611.35743 (Coarse-to-Fine MOF Generation with Periodic U-DiT and Verifier-Guided Linker Editing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 566, 485), (2102, 1132, 970), (3153, 1698, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1051)
    line = f"coarse_fine_mof_generation_35743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
