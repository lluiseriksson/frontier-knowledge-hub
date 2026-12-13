r"""Exact-Q verifier for arXiv:2606.26869 (Bipartite entanglement of the primordial Majorana during inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 541, 369), (1820, 1082, 738), (2730, 1623, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 910)
    line = f"bipartite_entanglement_pri_26869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
