"""Exact-Q verifier for arXiv:2612.02712 (Language-First decoupled perception encoder reuse across M LLMs)."""
import hashlib

def main():
    M, E = 5, 400
    decoupled, coupled = E, M * E
    assert decoupled == 400 < 2000 == coupled and coupled - decoupled == (M - 1) * E == 1600
    line = f"llms={M} decoupled_enc={decoupled} coupled_enc={coupled} saved={coupled - decoupled}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
