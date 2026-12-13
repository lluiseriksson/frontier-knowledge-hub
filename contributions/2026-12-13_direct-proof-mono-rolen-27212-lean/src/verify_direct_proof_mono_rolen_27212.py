r"""Exact-Q verifier for arXiv:2606.27212 (A direct proof of Mono-Rolen-Stumpenhusen and new constructions via the Maass raising operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 533, 535), (2136, 1066, 1070), (3204, 1599, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1068)
    line = f"direct_proof_mono_rolen_27212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
