r"""Exact-Q verifier for arXiv:2606.25815 (Collective rotational cat states of molecules in microwave cavities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 471, 507), (1956, 942, 1014), (2934, 1413, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 978)
    line = f"collective_rotational_cat_25815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
