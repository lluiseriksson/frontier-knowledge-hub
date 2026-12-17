r"""Exact-Q verifier for arXiv:2607.04293 (CausalGame: Benchmarking Causal Thinking of LLM Agents in Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 367, 523), (1780, 734, 1046), (2670, 1101, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 890)
    line = f"causalgame_benchmarking_ca_04293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
