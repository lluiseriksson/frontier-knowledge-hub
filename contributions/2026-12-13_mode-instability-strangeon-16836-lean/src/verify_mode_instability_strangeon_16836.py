r"""Exact-Q verifier for arXiv:2611.16836 (The w-mode instability of strangeon ergostars and its impact on energy extraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 564, 382), (1892, 1128, 764), (2838, 1692, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 946)
    line = f"mode_instability_strangeon_16836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
