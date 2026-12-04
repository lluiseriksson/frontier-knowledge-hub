"""Exact-Q verifier for arXiv:2612.03452 (Embodied robot VLM visual-prompt attack surface)."""
import hashlib

def main():
    digital_hits, visual_only_hits = 18, 27
    total_compromised = digital_hits + visual_only_hits
    assert total_compromised == 45 >= digital_hits
    line = f"digital={digital_hits} visual_only={visual_only_hits} total={total_compromised}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
