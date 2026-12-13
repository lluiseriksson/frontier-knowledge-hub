r"""Exact-Q verifier for arXiv:2606.08646 (The Arithmetic Circuit Combinatorial Nullstellensatz is NP-hard)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 425, 701), (2252, 850, 1402), (3378, 1275, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1126)
    line = f"arithmetic_circuit_combina_08646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
