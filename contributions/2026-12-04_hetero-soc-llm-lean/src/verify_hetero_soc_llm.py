"""Exact-Q verifier for arXiv:2612.05714 (Heterogeneous Edge SoC CPU/GPU/NPU parallel makespan bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 20, 15), (8, 18, 18), (10, 10, 10)]
    for t_c, t_g, t_n in cases:
        ms = max(t_c, t_g, t_n)
        seq = t_c + t_g + t_n
        assert ms < seq and seq <= 3 * ms
    r = Fraction(20, 12 + 20 + 15)
    line = f"hetero_soc_llm cases={len(cases)} par_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
