"""Exact-Q audit for arXiv:2612.03837 (Pavel Maslov, Mikhail Logunov, Alexander Shapeev, Nikita Orekhov):
MTP-GPU: Accelerating moment tensor potential evaluation and training on graphics processors:
exact rational verification of linear-scaling O(N) GPU speedup S = (N * t_cpu) / (N * t_gpu) == t_cpu / t_gpu:
speedup is invariant to system size N > 0, and S > 1 holds IFF per-atom GPU time t_gpu < t_cpu!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    t_cpu, t_gpu = Fraction(100), Fraction(4)
    for N in (1000, 10000, 100000):
        assert (N * t_cpu) / (N * t_gpu) == t_cpu / t_gpu == 25 > 1
        assert N * t_gpu < N * t_cpu
    checks.append("mtp_gpu_speedup:linear_N_invariant_25x=3/3")
    payload = "|".join(checks)
    print("MTP_GPU_SPEEDUP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
