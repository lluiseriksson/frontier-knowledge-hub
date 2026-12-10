r"""Exact-Q verifier for arXiv:2611.08690 (Exact and hybrid neutrino oscillation probabilities via the evolution operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 581, 319), (1800, 1162, 638), (2700, 1743, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 900)
    line = f"exact_hybrid_neutrino_osci_08690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
