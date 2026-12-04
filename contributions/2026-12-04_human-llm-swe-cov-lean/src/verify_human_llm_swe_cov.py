"""Exact-Q verifier for arXiv:2612.01451 (Human vs LLM SWE-research finding inclusion-exclusion union size)."""
import hashlib

def main():
    n_h, n_l, n_both = 42, 38, 25
    n_union = n_h + n_l - n_both
    assert n_union == 55 and n_union + n_both == n_h + n_l
    line = f"human={n_h} llm={n_l} overlap={n_both} union={n_union}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
