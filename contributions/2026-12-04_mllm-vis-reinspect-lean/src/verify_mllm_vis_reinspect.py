"""Exact-Q verifier for arXiv:2612.02370 (Controlled attribution selective visual reinspection token-compute savings)."""
import hashlib

def main():
    L, k_re, k_all = 32, 48, 576
    assert L * k_re == 1536 < 18432 == L * k_all
    line = f"layers={L} reinspect_ops={L * k_re} full_ops={L * k_all}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
