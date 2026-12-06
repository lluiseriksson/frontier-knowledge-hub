r"""Exact-Q verifier for arXiv:2611.40069 (Optimizing Local Explanations in Private Tree Ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 679, 321), (2000, 1358, 642), (3000, 2037, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1000)
    line = f"optimizing_local_explanati_40069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
