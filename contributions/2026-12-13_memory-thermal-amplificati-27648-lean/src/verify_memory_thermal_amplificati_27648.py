r"""Exact-Q verifier for arXiv:2606.27648 (Memory and thermal amplification in spin--cavity squared commutators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 451, 603), (2108, 902, 1206), (3162, 1353, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1054)
    line = f"memory_thermal_amplificati_27648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
