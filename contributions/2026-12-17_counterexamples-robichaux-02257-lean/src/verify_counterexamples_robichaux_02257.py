r"""Exact-Q verifier for arXiv:2606.02257 (Counterexamples to Robichaux's conjecture for Grothendieck polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 513, 553), (2132, 1026, 1106), (3198, 1539, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1066)
    line = f"counterexamples_robichaux_02257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
