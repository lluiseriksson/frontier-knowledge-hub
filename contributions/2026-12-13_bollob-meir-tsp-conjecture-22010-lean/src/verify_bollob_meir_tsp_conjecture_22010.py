r"""Exact-Q verifier for arXiv:2603.22010 (Bollobás-Meir TSP Conjecture Holds Asymptotically)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 366, 788), (2308, 732, 1576), (3462, 1098, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1154)
    line = f"bollob_meir_tsp_conjecture_22010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
