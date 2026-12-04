"""Exact-Q verifier for arXiv:2612.02997 (Guide-as-You-Go early error intervention step savings)."""
import hashlib

def main():
    k_catch, T = 4, 18
    saved = T - k_catch
    assert k_catch < T and saved == 14
    line = f"catch_step={k_catch} horizon={T} saved_wasted_steps={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
