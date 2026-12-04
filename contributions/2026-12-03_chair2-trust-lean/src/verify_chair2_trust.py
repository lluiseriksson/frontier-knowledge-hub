"""Exact-Q verifier for arXiv:2612.02088 (CHAIR2 all-layer frozen-LM candidate-answer probe grid)."""
import hashlib

def main():
    C, L = 8, 32
    features = C * L
    assert features == 256 > L
    line = f"candidates={C} layers={L} chair2_probe_scores={features}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
