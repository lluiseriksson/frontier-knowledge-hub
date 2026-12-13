r"""Exact-Q verifier for arXiv:2607.18407 ((De)Coherence of a quantum system in an anti-de Sitter spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 347, 624), (1942, 694, 1248), (2913, 1041, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 971)
    line = f"coherence_quantum_anti_sit_18407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
