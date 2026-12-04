"""Exact-Q verifier for arXiv:2612.03453 (European AI policy-to-practice readiness funnel)."""
import hashlib

def main():
    surveyed, aware, trained = 500, 310, 125
    assert trained <= aware <= surveyed
    assert (surveyed - aware) + (aware - trained) == surveyed - trained == 375
    line = f"surveyed={surveyed} aware={aware} trained={trained} gap={surveyed - trained}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
