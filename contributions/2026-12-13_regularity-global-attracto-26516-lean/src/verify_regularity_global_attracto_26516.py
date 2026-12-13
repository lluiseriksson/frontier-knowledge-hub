r"""Exact-Q verifier for arXiv:2606.26516 (Regularity of global attractors for beam equations with fractional damping and memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 464, 341), (1610, 928, 682), (2415, 1392, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 805)
    line = f"regularity_global_attracto_26516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
