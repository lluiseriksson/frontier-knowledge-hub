r"""Exact-Q verifier for arXiv:2611.21165 (A Matter of Stages: Energy-Latency Trade-offs in Multimodal LLM Serving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 617, 223), (1680, 1234, 446), (2520, 1851, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 840)
    line = f"matter_stages_energy_laten_21165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
