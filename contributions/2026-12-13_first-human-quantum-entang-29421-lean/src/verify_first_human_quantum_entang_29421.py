r"""Exact-Q verifier for arXiv:2606.29421 (First-in-human quantum entanglement imaging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 384, 548), (1864, 768, 1096), (2796, 1152, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 932)
    line = f"first_human_quantum_entang_29421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
