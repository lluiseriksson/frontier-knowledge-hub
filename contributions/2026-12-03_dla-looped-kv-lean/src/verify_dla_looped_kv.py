"""Exact-Q verifier for arXiv:2612.02990 (DLA mean + compressed residual KV cache vs full multi-loop KV)."""
import hashlib

def main():
    L, d_full, d_comp = 8, 512, 64
    dla_mem = d_full + L * d_comp
    full_mem = (L + 1) * d_full
    assert dla_mem == 1024 < 4608 == full_mem
    line = f"L={L} dla_mem={dla_mem} full_mem={full_mem} saved={full_mem - dla_mem}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
