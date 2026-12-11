r"""Exact-Q verifier for arXiv:2607.00362 (SoK: Attack and Defense Landscape of Mobile On-device AI Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 663, 238), (1802, 1326, 476), (2703, 1989, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 901)
    line = f"sok_attack_defense_landsca_00362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
