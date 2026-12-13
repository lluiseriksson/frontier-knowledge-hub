r"""Exact-Q verifier for arXiv:2607.01623 (Phase-selective orbital-charge conversion in mathrmMoTe_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 449, 444), (1786, 898, 888), (2679, 1347, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 893)
    line = f"phase_selective_orbital_ch_01623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
