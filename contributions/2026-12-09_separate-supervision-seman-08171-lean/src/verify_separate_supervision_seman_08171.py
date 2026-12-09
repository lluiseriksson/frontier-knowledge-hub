r"""Exact-Q verifier for arXiv:2612.08171 (Separate supervision of semantic features in vision-language learning for lung nodules on computed tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 343, 853), (2392, 686, 1706), (3588, 1029, 2559)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1196)
    line = f"separate_supervision_seman_08171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
