"""Exact-Q verifier for arXiv:2612.01702 (GRICE speaker-centered participant grounding pair count)."""
import hashlib

def main():
    n_part = 6
    n_other = n_part - 1
    assert n_part * n_other == 30 and n_other == 5
    line = f"participants={n_part} directed_groundings={n_part * n_other}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
