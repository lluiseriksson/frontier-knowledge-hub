"""Exact-Q verifier for arXiv:2612.02952 (ReSOAR responsive emergency-stop braking distance savings)."""
import hashlib

def main():
    vel, t_mllm, t_resoar = 15, 40, 4
    assert t_resoar <= t_mllm
    saved_dist = vel * (t_mllm - t_resoar)
    assert vel * t_mllm - vel * t_resoar == saved_dist == 540
    line = f"vel={vel} t_slow={t_mllm} t_fast={t_resoar} saved_dist={saved_dist}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
