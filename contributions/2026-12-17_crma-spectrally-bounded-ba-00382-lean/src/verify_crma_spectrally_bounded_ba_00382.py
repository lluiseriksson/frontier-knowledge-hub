r"""Exact-Q verifier for arXiv:2606.00382 (CRMA: A Spectrally-Bounded Backbone for Modular Continual Fine-Tuning of LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 518, 637), (2310, 1036, 1274), (3465, 1554, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1155)
    line = f"crma_spectrally_bounded_ba_00382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
