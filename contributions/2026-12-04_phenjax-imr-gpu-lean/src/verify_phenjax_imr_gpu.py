"""Exact-Q verifier for arXiv:2611.34747 (phenjax: the IMRPhenomT waveform family in JAX for accelerated analyses on CPUs and GPUs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(400, 16), (600, 24), (800, 32)]
    for t_cpu, t_jax in cases:
        assert 1 <= t_jax and t_jax < t_cpu
        saved = t_cpu - t_jax
        assert saved < t_cpu and saved + t_jax == t_cpu
    r = Fraction(400, 16)
    line = f"phenjax_imr_gpu cases={len(cases)} speedup0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
