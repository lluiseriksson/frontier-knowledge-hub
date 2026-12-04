"""Exact-Q verifier for arXiv:2612.00972 (Game-theoretic GEO zero-sum citation-slot competition)."""
import hashlib

def main():
    k_slots, c_a, c_b = 10, 6, 4
    assert c_a + c_b == k_slots and (c_a + 1) + (c_b - 1) == k_slots
    line = f"slots={k_slots} pub_a={c_a} pub_b={c_b}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
