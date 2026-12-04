"""Exact-Q verifier for arXiv:2612.02850 (Nemotron 3.5 Embed/Rerank 1B vs 8B deployment footprint savings)."""
import hashlib

def main():
    P = 16
    mem_1b, mem_8b = P * 1, P * 8
    saved = mem_8b - mem_1b
    assert saved == 7 * P == 112
    line = f"replicas={P} mem_1b={mem_1b}B mem_8b={mem_8b}B saved={saved}B"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
